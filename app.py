"""Step 10: the Streamlit dashboard that shows everything on one page."""
import calendar

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from whynot import backtest, checks, data, risk
from whynot.decision import MEANINGS

NAMES = {"trend": "Trend", "volatility": "Volatility", "bonds": "Bond market worry",
         "fear_gap": "Fear gap", "breadth": "Market breadth"}
LIGHTS = {"GREEN": "🟢", "AMBER": "🟠", "RED": "🔴"}

# Colours. WhyNot is always green and buy and hold is always blue.
GREEN, BLUE, SLATE, GRID = "#1F9E80", "#3570B8", "#4F7396", "#B4D3F0"
SCORE_COLOURS = {1: "#137A61", 0: "#456580", -1: "#B3261E"}

STYLE = """<style>
.block-container {padding-top: 4.5rem; max-width: 1150px;}
[class*="st-key-card"] {background: #E1ECF8; border-radius: 18px; padding: 1.1rem 1.3rem;}
[data-testid="stCaptionContainer"] {color: #456580; opacity: 1;}
.panel {background: #C5E2F7; border-radius: 12px; padding: .55rem .9rem; margin-bottom: .5rem;
        min-height: 5.2rem; display: flex; justify-content: space-between;
        align-items: center; gap: .8rem;}
.st-key-card_decision .panel {min-height: 7.4rem;}
.panel small {color: #456580; display: block;}
.panel b.value {font-size: 1.35rem; white-space: nowrap;}
.decision {font-size: 2.6rem; font-weight: 700; line-height: 1.1;}
.reason {background: #C5E2F7; border-radius: 12px; padding: .9rem 1.1rem; font-size: 1.1rem;
         margin-top: .7rem;}
</style>"""


@st.cache_data(show_spinner="Getting the prices and running the backtest...")
def load_results():
    """Run the backtest once and remember it, so the page stays fast."""
    if not all((data.DATA_FOLDER / f"{name}.csv").exists() for name in data.TICKERS):
        data.save_data()  # a new copy, such as the online one, has no prices yet
    prices, scores = checks.older_data()
    days, trades = backtest.run_backtest(prices, scores)
    return prices, scores, days, trades


def card(name, title):
    """A rounded pale blue box with a title."""
    box = st.container(key=f"card_{name}")
    box.markdown(f"##### {title}")
    return box


def panel(title, text, value, colour="#2F4B63"):
    """A small darker box inside a card: words on the left, a big value on the right."""
    st.html(f'<div class="panel"><div><b>{title}</b><small>{text}</small></div>'
            f'<b class="value" style="color:{colour}">{value}</b></div>')


def draw(chart, height, **layout):
    """Give every chart the same look and put it on the page."""
    chart.update_layout(height=height, margin={"t": 10, "b": 10, "l": 10, "r": 10},
                        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                        legend={"orientation": "h", "y": 1.15}, **layout)
    chart.update_xaxes(showgrid=False)
    chart.update_yaxes(gridcolor=GRID, zeroline=False)
    st.plotly_chart(chart, config={"displayModeBar": False})


def choose_day(dates):
    """Three lists that only offer days when the market was open. The page updates at once."""
    year_box, month_box, day_box = st.columns(3)
    year = year_box.selectbox("Year", sorted(set(dates.year), reverse=True))
    dates = dates[dates.year == year]
    month = month_box.selectbox("Month", sorted(set(dates.month), reverse=True),
                                format_func=lambda number: calendar.month_name[number])
    dates = dates[dates.month == month]
    return day_box.selectbox("Day", list(dates[::-1]), format_func=lambda day: f"{day:%a} {day.day}")


def show_decision(date, scores, days, trades):
    """The decision for the chosen day, the reason, the five scores and the confidence level."""
    decision, day = days.loc[date], scores.loc[date]
    title = "Why not?" if decision["action"] == "STAY OUT" else "Why?"
    with card("decision", f"Decision on {date:%d %B %Y}"):
        st.html(f'<div class="decision">{decision["action"]}</div>'
                f'<div class="reason"><b>{title}</b> {decision["reason"]}</div>')

        for column, (factor, name) in zip(st.columns(5), NAMES.items()):
            meaning = MEANINGS[factor].get(day[factor], "nothing unusual").capitalize()
            with column:
                panel(name, meaning, f"{day[factor]:+d}" if day[factor] else "0",
                      SCORE_COLOURS[day[factor]])

        confidence = checks.confidence_level(scores, trades)
        if day["total"] in confidence.index:
            past = confidence.loc[day["total"]]
            st.write(f"**Confidence level:** {past['won']:.0f} of {past['trades']:.0f} past trades "
                     f"bought at a total of {day['total']} made money ({past['win_rate']:.0f}%).")
        else:
            st.write(f"**Confidence level:** no past trade was bought at a total of {day['total']}.")


def account_chart(older_prices, days):
    """WhyNot's account value next to buying and holding SPY."""
    hold = backtest.START_MONEY / (1 + backtest.COST) * older_prices["Close"] / older_prices["Open"].iloc[1]
    hold.iloc[0] = backtest.START_MONEY         # we buy on the second morning
    hold.iloc[-1] *= 1 - backtest.COST          # and sell on the last day
    chart = go.Figure()
    for name, values, colour in [("WhyNot", days["account"], GREEN), ("Buy and hold", hold, BLUE)]:
        chart.add_scatter(x=values.index, y=values, name=name, line={"color": colour, "width": 2},
                          hovertemplate="$%{y:,.0f}")
    return chart


def show_results(older_prices, days, trades):
    """The main numbers and the account chart, next to buy and hold."""
    final = days["account"].iloc[-1]
    months = (days.index[-1] - days.index[0]).days / 30.44
    monthly = ((final / backtest.START_MONEY) ** (1 / months) - 1) * 100
    wins = (trades["profit"] > 0).sum()
    with card("results", "Results: $10,000 at the start"):
        columns = st.columns(4)
        with columns[0]:
            panel("WhyNot", f"Largest drop {backtest.largest_drop(days['account']):.1f}%",
                  f"${final:,.0f}", SCORE_COLOURS[1])
        with columns[1]:
            panel("Buy and hold", f"Largest drop {backtest.largest_drop(older_prices['Close']):.1f}%",
                  f"${backtest.buy_and_hold(older_prices):,.0f}", BLUE)
        with columns[2]:
            panel("Average month", f"Target {risk.MONTHLY_TARGET:.0%}", f"{monthly:.2f}%")
        with columns[3]:
            panel("Win rate", f"{wins} of {len(trades)} trades", f"{wins / len(trades):.0%}")
        draw(account_chart(older_prices, days), 320, hovermode="x unified",
             yaxis_tickprefix="$", yaxis_tickformat=",")


def on_my_computer():
    """True when the dashboard runs locally, False when it is online."""
    return (st.context.url or "http://localhost").startswith(("http://localhost", "http://127.0.0.1"))


def show_switches(prices, scores):
    """Turn factors off and compare. Every new version is counted by the overfitting meter."""
    with card("switches", "Factor switches"):
        if on_my_computer():
            st.write("Turn factors off, then press the button. **Each new combination counts as "
                     "one more version tried** in the overfitting meter.")
        else:
            st.write("Turn factors off, then press the button. Tests by online visitors are not "
                     "added to the overfitting meter, which counts the versions tried while building.")
        with st.form("switches", border=False):
            switches = {factor: column.toggle(name, value=True)
                        for column, (factor, name) in zip(st.columns(5), NAMES.items())}
            pressed = st.form_submit_button("Test this version", type="primary")

        off = [factor for factor, on in switches.items() if not on]
        if pressed and off:
            changed = scores
            for factor in off:
                changed = checks.replace_factor(changed, factor, 0)
            label = f"{', '.join(off)} off"
            table = pd.DataFrame({"all five": checks.summarise(prices, scores),
                                  label: checks.summarise(prices, changed)}).T
            if on_my_computer():  # online visitors must not change my count of versions
                checks.log_switches(table)
            for name, row in table.iterrows():
                panel(name.capitalize(), f"Largest drop {row['largest_drop']:.1f}%, owned SPY on "
                      f"{row['days_owned']:.0f}% of days, {row['trades']:.0f} trades",
                      f"${row['final']:,.0f}")
        elif pressed:
            st.write("All five factors are on, so this is the normal version.")
        st.caption("With a factor off, +2 is harder to reach, so part of any change comes from that.")


def show_overfitting():
    """The overfitting meter."""
    meter = checks.overfitting_meter()
    with card("overfitting", f"Overfitting meter: {LIGHTS[meter['overall']]} {meter['overall']}"):
        panel("Versions tried", "Green below 30", f"{LIGHTS[meter['versions_light']]} {meter['versions']}")
        panel("Settings used", "Green below 10, red from 20",
              f"{LIGHTS[meter['settings_light']]} {meter['settings']}")


def show_luck(trades):
    """The luck test: 1,000 random versions of the past."""
    luck = checks.luck_test(trades)
    low, high = luck["final"].quantile([0.05, 0.95])
    lost = (luck["final"] < backtest.START_MONEY).mean()
    chart = go.Figure(go.Histogram(x=luck["final"], marker_color=GREEN,
                                   hovertemplate="$%{x}: %{y} versions<extra></extra>"))
    chart.add_vline(x=backtest.START_MONEY, line_dash="dash", line_color=SLATE)
    with card("luck", "Luck test"):
        st.write(f"In 1,000 random versions of the past, 9 out of 10 ended between "
                 f"**\\${low:,.0f}** and **\\${high:,.0f}**. {lost:.0%} lost money.")
        draw(chart, 200, bargap=0.08, xaxis_tickprefix="$", xaxis_tickformat=",")
        st.caption("Bars show how many versions ended at each amount. "
                   "The dashed line is the $10,000 start.")


st.set_page_config(page_title="WhyNot", layout="wide")
st.html(STYLE)
try:
    prices, scores, days, trades = load_results()
except Exception as problem:  # Yahoo sometimes refuses or limits downloads
    print(f"Could not load the prices: {problem!r}")
    st.error("The prices could not be loaded from Yahoo Finance. Please wait a minute and try again.")
    st.button("Try again")
    st.stop()
older_prices = prices.loc[scores.index]
first, last = scores.index[0].date(), scores.index[-1].date()

with st.container(key="card_title"):
    title, picker = st.columns([1, 1], vertical_alignment="center")
    title.markdown("## WhyNot\nFive factors. One decision. Every reason shown.")
    with picker:
        date = choose_day(scores.index)
    st.caption(f"Past data only, {first:%d %B %Y} to {last:%d %B %Y}. The final test on "
               "newer data is in the backtest report. No real money is used.")

show_decision(date, scores, days, trades)
show_results(older_prices, days, trades)
show_switches(prices, scores)  # before the meter, so a new test is counted straight away
left, right = st.columns(2)
with left:
    show_overfitting()
with right:
    show_luck(trades)
