"""The signed-out homepage: menu, headline, working program finder, demo cards.

app.py passes in real data (programs, deadlines, pay, colleges) and a
translate-and-escape function called ``th``. Nothing here is made up: if a
piece of data is missing, that piece is left out.

Styles are in styles/redesign.css. Translations are in i18n.py: every part
with hand-written translations has the class "sp-i18n", which tells the
automatic translator to skip it. Live data (dates, grades, job names) has no
such class, so the automatic translator covers it.
"""

from __future__ import annotations

import base64
import html
import json
import re
from functools import lru_cache

ROWS_SHOWN = 5

# Program flags the finder filters on. Keep in step with FINDER_FILTERS.
FLAG_OPEN, FLAG_FREE, FLAG_STIPEND, FLAG_NYC, FLAG_VIRTUAL = 1, 2, 4, 8, 16
FINDER_FILTERS = (
    (FLAG_OPEN, "Open now"),
    (FLAG_FREE, "Free"),
    (FLAG_STIPEND, "Pays a stipend"),
    (FLAG_NYC, "NYC only"),
    (FLAG_VIRTUAL, "Virtual"),
)
GRADES = ("9", "10", "11", "12")

# (name shown, words to look for in the listings). Shown only when found.
KNOWN_HOSTS = (
    ("MIT", ("MIT",)),
    ("Columbia", ("Columbia",)),
    ("NASA", ("NASA",)),
    ("NYU", ("NYU",)),
    ("Memorial Sloan Kettering", ("Memorial Sloan Kettering", "MSK")),
    ("American Museum of Natural History", ("American Museum of Natural History",)),
    ("Rockefeller University", ("Rockefeller University",)),
    ("Cooper Union", ("Cooper Union",)),
    ("CUNY", ("CUNY", "City College")),
    ("Stanford", ("Stanford",)),
)

# st.html removes inline <svg>, so icons are drawn by the style sheet and
# larger drawings are embedded as pictures.
ICON_SEARCH = '<i class="sp-ico sp-ico-search" aria-hidden="true"></i>'
ICON_ARROW = '<i class="sp-ico sp-ico-arrow" aria-hidden="true"></i>'


def picture(svg, css_class, width, height):
    """An SVG drawing as an <img>, for places where inline SVG is removed."""

    encoded = base64.b64encode(svg.encode("utf-8")).decode("ascii")
    return (
        f'<img class="{css_class}" src="data:image/svg+xml;base64,{encoded}" '
        f'width="{width}" height="{height}" alt="" aria-hidden="true">'
    )


def logo_with_picture(logo_html):
    """The site's logo with its drawn mark turned into a picture."""

    found = re.search(r"<svg[^>]*>([\s\S]*?)</svg>", logo_html)
    if not found:
        return logo_html
    mark = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">{found.group(1)}</svg>'
    return logo_html[: found.start()] + picture(mark, "sp-logo-mark", 36, 36) + logo_html[found.end():]


# ------------------------------------------------------------
# The lines behind the headline: pathways that lead into the finder,
# drawn like the S in the logo (they start at a dot and end in an arrow).
# ------------------------------------------------------------

_LINE_STYLE = """
.sp-line { stroke: #DCE8E5; stroke-width: 1.5; }
.sp-line-teal { stroke: #14B8A6; }
.sp-line-blue { stroke: #018FC7; }
.sp-line-teal, .sp-line-blue { stroke-width: 2.5; stroke-linecap: round; stroke-dasharray: 1500; }
.sp-stop { fill: #F4F8F7; stroke: #CFE3DF; stroke-width: 1.5; }
.sp-stop-teal { fill: #FFFFFF; stroke: #14B8A6; stroke-width: 2.5; }
.sp-stop-blue { fill: #FFFFFF; stroke: #018FC7; stroke-width: 2.5; }
@media (prefers-reduced-motion: no-preference) {
  .sp-line-teal { animation: draw 1.6s 0.15s cubic-bezier(0.3, 0, 0.2, 1) both; }
  .sp-line-blue { animation: draw 1.6s 0.45s cubic-bezier(0.3, 0, 0.2, 1) both; }
  .sp-stop-teal, .sp-stop-blue { transform-box: fill-box; transform-origin: center; animation: pop 0.4s 0.9s ease-out both; }
}
@keyframes draw { from { stroke-dashoffset: 1500; } to { stroke-dashoffset: 0; } }
@keyframes pop { from { opacity: 0; transform: scale(0.4); } to { opacity: 1; transform: none; } }
"""


@lru_cache(maxsize=1)
def pathway_lines():
    """Thin route lines that bend from the page edge into the finder frame."""

    middle, frame_half = 1300, 560
    left_edge = middle - frame_half
    lines = []
    dots = []
    count = 6
    for index in range(count):
        first = 40 + 12 * (count - 1 - index)  # radius of the first bend
        x = 616 + first
        second = left_edge - x + 8  # radius of the bend into the frame
        for side in ("left", "right"):
            top = 236 if side == "left" else 322
            low = 560 if side == "left" else 640

            def at(value, side=side):
                return value if side == "left" else 2 * middle - value

            turn_in, turn_out = ("1", "0") if side == "left" else ("0", "1")
            path = (
                f"M{at(-40)} {top - first}H{at(616)}"
                f"A{first} {first} 0 0 {turn_in} {at(x)} {top}"
                f"V{low}A{second} {second} 0 0 {turn_out} {at(x + second)} {low + second}H{at(left_edge + 60)}"
            )
            tone = ""
            if side == "left" and index == 2:
                tone = " sp-line-teal"
            elif side == "right" and index == 3:
                tone = " sp-line-blue"
            lines.append((bool(tone), f'<path class="sp-line{tone}" d="{path}"/>'))
            if (side, index) in {("left", 0), ("left", 4), ("right", 1), ("right", 5)}:
                height = top + (58 if index < 3 else 132)
                dots.append(f'<circle class="sp-stop" cx="{at(x)}" cy="{height}" r="4"/>')
            if tone:
                stop = "sp-stop sp-stop-teal" if side == "left" else "sp-stop sp-stop-blue"
                dots.append(f'<circle class="{stop}" cx="{at(x)}" cy="{top + 96}" r="5"/>')
    lines.sort(key=lambda item: item[0])  # colored lines on top
    drawing = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2600 820" fill="none">'
        f"<style>{_LINE_STYLE}</style>"
        + "".join(line for _colored, line in lines)
        + "".join(dots)
        + "</svg>"
    )
    return picture(drawing, "sp-home-lines", 2600, 820)


# ------------------------------------------------------------
# The finder
# ------------------------------------------------------------

def stars_html(stars):
    stars = max(0, min(5, int(stars or 0)))
    return (
        f'<span class="sp-top-stars" role="img" aria-label="{stars} out of 5 selectivity">'
        + "★" * stars
        + f'<span class="sp-top-stars-off">{"★" * (5 - stars)}</span></span>'
    )


def finder_row_html(row, th):
    """One program, in the same shape as a card on the Opportunities page."""

    e = html.escape
    look = {"text": " sp-opp-tile-text", "icon": " sp-opp-tile-icon"}.get(row["look"], "")

    def fact(key, label, value, tone, note):
        return (
            f'<div class="sp-fact sp-fact-{key} sp-fact-is-{e(tone)}"><dt class="sp-i18n">{th(label)}</dt>'
            f"<dd><span>{e(value)}</span><small>{e(note)}</small></dd></div>"
        )

    return (
        '<li class="sp-opp-card">'
        f'<div class="sp-opp-side sp-opp-{e(row["tone"])}">'
        '<div class="sp-opp-tile" aria-hidden="true">'
        f'<span class="sp-opp-tile-top">{e(row["top"])}</span>'
        f'<span class="sp-opp-tile-main{look}">{e(row["main"])}</span></div>'
        f'<div class="sp-opp-when">{e(row["when"])}</div></div>'
        '<div class="sp-top-body">'
        f'<div class="sp-top-name notranslate" role="heading" aria-level="3" translate="no">{e(row["name"])}</div>'
        f'<div class="sp-top-org notranslate" translate="no">{e(row["org"])}</div>'
        f'<div class="sp-top-meta">{stars_html(row["stars"])}<span class="sp-top-kind">{e(row["kind"])}</span></div>'
        "</div>"
        '<dl class="sp-facts">'
        + fact("who", "Who can apply", row["who"], "plain", row["who_note"])
        + fact("cost", "Cost", row["cost"], row["cost_tone"], row["cost_note"])
        + fact("stipend", "Stipend", row["stipend"], row["stipend_tone"], row["stipend_note"])
        + "</dl></li>"
    )


def finder_html(rows, th):
    """The finder frame with its first rows, so it reads well before any script runs."""

    total = len(rows)
    grade_buttons = "".join(
        f'<button type="button" role="radio" aria-checked="{"true" if not grade else "false"}" '
        f'data-grade="{grade}">{th("Any grade") if not grade else grade}</button>'
        for grade in ("",) + GRADES
    )
    filter_buttons = "".join(
        f'<button type="button" aria-pressed="false" data-flag="{flag}">{th(label)}</button>'
        for flag, label in FINDER_FILTERS
    )
    return (
        '<section class="sp-finder" id="sp-finder" aria-labelledby="sp-finder-title">'
        f'<h2 class="sp-sr sp-i18n" id="sp-finder-title">{th("Program finder")}</h2>'
        '<div class="sp-finder-top sp-i18n">'
        f'<label class="sp-finder-search">{ICON_SEARCH}<span class="sp-sr">{th("Search programs")}</span>'
        f'<input type="search" autocomplete="off" spellcheck="false" placeholder="{th("Program, school or subject")}"></label>'
        '<p class="sp-finder-count" role="status" aria-live="polite">'
        f'<strong>{total}</strong> <span>{th("programs")}</span></p>'
        "</div>"
        '<div class="sp-finder-filters sp-i18n">'
        f'<div class="sp-seg" role="radiogroup" aria-label="{th("Your grade")}">{grade_buttons}</div>'
        f'<div class="sp-toggles" role="group" aria-label="{th("Filters")}">{filter_buttons}</div>'
        "</div>"
        '<div class="sp-facts-head sp-i18n" aria-hidden="true">'
        f'<span>{th("Program")}</span><span>{th("Who can apply")}</span><span>{th("Cost")}</span><span>{th("Stipend")}</span>'
        "</div>"
        '<ul class="sp-finder-rows">'
        + "".join(finder_row_html(row, th) for row in rows[:ROWS_SHOWN])
        + "</ul>"
        '<div class="sp-finder-empty sp-i18n" hidden>'
        f'<p>{th("No programs match all of these filters.")}</p>'
        f'<button type="button" class="sp-btn sp-btn-line" data-clear>{th("Clear filters")}</button></div>'
        '<div class="sp-finder-foot sp-i18n">'
        f'<p>{th("Showing")} <b data-shown>{min(total, ROWS_SHOWN)}</b> {th("of")} <b data-total>{total}</b></p>'
        f'<a class="sp-more" href="#sp-landing-auth" target="_self" data-auth="create">{th("See them all with a free account")}{ICON_ARROW}</a>'
        "</div></section>"
    )


def finder_script(rows):
    """Search and filters for the finder, run in the visitor's browser."""

    looks = {"day": 0, "text": 1, "icon": 2}
    data = []
    for row in rows:
        seen = f'{row["name"]} {row["org"]} {row["kind"]}'.casefold()
        words = sorted(set(str(row.get("words") or "").casefold().split()), key=len, reverse=True)
        extra = []
        for word in words:
            if word not in seen and not any(word in kept for kept in extra):
                extra.append(word)
        data.append([
            row["name"], row["org"], row["kind"], row["stars"],
            row["tone"], row["top"], row["main"], looks.get(row["look"], 0), row["when"],
            row["who"], row["who_note"],
            row["cost"], row["cost_tone"], row["cost_note"],
            row["stipend"], row["stipend_tone"], row["stipend_note"],
            row["grades"], row["flags"], " ".join(extra),
        ])
    # "<" is escaped so the page's HTML cleaner never mistakes data for a tag.
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    return "<script>" + _FINDER_JS.replace("__ROWS__", str(ROWS_SHOWN)).replace("__DATA__", payload) + "</script>"


_FINDER_JS = """
(function () {
  var DATA = __DATA__, SHOW = __ROWS__;
  var calm = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function goTo(id) {
    // Sign-in links go to the form itself, not to the text beside it.
    var target = (id === "sp-landing-auth" && document.querySelector(".st-key-landing_auth_card")) || document.getElementById(id);
    if (target) { target.scrollIntoView({ behavior: calm ? "auto" : "smooth", block: "start" }); }
    return !!target;
  }

  function pickAuth(mode) {
    var options = document.querySelectorAll('.st-key-landing_auth_mode [role="radiogroup"] label');
    var option = options[mode === "create" ? 1 : 0];
    var input = option && option.querySelector("input");
    // Focus first without scrolling: a plain click would jump the page.
    if (input && !input.checked) { input.focus({ preventScroll: true }); option.click(); }
  }

  function start() {
    var home = document.querySelector(".sp-home");
    var root = document.getElementById("sp-finder");
    if (!home || !root) { return false; }
    if (root.getAttribute("data-ready")) { return true; }
    root.setAttribute("data-ready", "1");

    var list = root.querySelector(".sp-finder-rows");
    var blank = list.children[0] ? list.children[0].cloneNode(true) : null;
    var box = root.querySelector("input");
    var count = root.querySelector(".sp-finder-count strong");
    var empty = root.querySelector(".sp-finder-empty");
    var foot = root.querySelector(".sp-finder-foot");
    var head = root.querySelector(".sp-facts-head");
    var state = { words: [], grade: "", flags: 0 }, counting = 0;

    DATA.forEach(function (p) { p.push((p[0] + " " + p[1] + " " + p[2]).toLowerCase() + " " + p[19]); });

    function keeps(p) {
      if (state.grade && !(p[17] & (1 << (+state.grade - 9)))) { return false; }
      var money = state.flags & 6;
      if (money && !(p[18] & money)) { return false; }
      var rest = state.flags & ~6;
      if ((p[18] & rest) !== rest) { return false; }
      return state.words.every(function (word) { return p[20].indexOf(word) !== -1; });
    }

    function put(node, selector, text) {
      var found = node.querySelector(selector);
      if (found) { found.textContent = text; }
    }

    function build(p) {
      var row = blank.cloneNode(true), side = row.querySelector(".sp-opp-side");
      side.className = "sp-opp-side sp-opp-" + p[4];
      put(row, ".sp-opp-tile-top", p[5]);
      var main = row.querySelector(".sp-opp-tile-main");
      main.className = "sp-opp-tile-main" + ["", " sp-opp-tile-text", " sp-opp-tile-icon"][p[7]];
      main.textContent = p[6];
      put(row, ".sp-opp-when", p[8]);
      put(row, ".sp-top-name", p[0]);
      put(row, ".sp-top-org", p[1]);
      put(row, ".sp-top-kind", p[2]);
      var stars = row.querySelector(".sp-top-stars");
      stars.setAttribute("aria-label", p[3] + " out of 5 selectivity");
      stars.firstChild.nodeValue = new Array(p[3] + 1).join("\\u2605");
      stars.querySelector(".sp-top-stars-off").textContent = new Array(6 - p[3]).join("\\u2605");
      [["who", p[9], "plain", p[10]], ["cost", p[11], p[12], p[13]], ["stipend", p[14], p[15], p[16]]].forEach(function (f) {
        var cell = row.querySelector(".sp-fact-" + f[0]);
        cell.className = "sp-fact sp-fact-" + f[0] + " sp-fact-is-" + f[2];
        put(cell, "dd span", f[1]);
        put(cell, "dd small", f[3]);
      });
      return row;
    }

    function roll(to) {
      window.cancelAnimationFrame(counting);
      var from = parseInt(count.textContent, 10) || 0, began = 0;
      if (calm || from === to) { count.textContent = to; return; }
      counting = window.requestAnimationFrame(function step(now) {
        began = began || now;
        var part = Math.min(1, (now - began) / 320);
        count.textContent = Math.round(from + (to - from) * (1 - Math.pow(1 - part, 3)));
        if (part < 1) { counting = window.requestAnimationFrame(step); }
      });
    }

    function draw() {
      var found = DATA.filter(keeps), rows = document.createDocumentFragment();
      found.slice(0, SHOW).forEach(function (p, index) {
        var row = build(p);
        row.style.setProperty("--i", index);
        rows.appendChild(row);
      });
      list.textContent = "";
      list.appendChild(rows);
      roll(found.length);
      list.hidden = head.hidden = foot.hidden = !found.length;
      empty.hidden = !!found.length;
      put(root, "[data-shown]", Math.min(SHOW, found.length));
      put(root, "[data-total]", found.length);
      home.classList.add("sp-drawn");
    }

    function mark() {
      root.querySelectorAll("[data-grade]").forEach(function (b) {
        var on = b.getAttribute("data-grade") === state.grade;
        b.setAttribute("aria-checked", on ? "true" : "false");
        b.tabIndex = on ? 0 : -1;
      });
      root.querySelectorAll("[data-flag]").forEach(function (b) {
        b.setAttribute("aria-pressed", state.flags & +b.getAttribute("data-flag") ? "true" : "false");
      });
    }

    if (blank) {
      box.addEventListener("input", function () {
        state.words = box.value.toLowerCase().split(/\\s+/).filter(Boolean);
        draw();
      });
      root.addEventListener("click", function (event) {
        var button = event.target.closest && event.target.closest("button");
        if (!button) { return; }
        if (button.hasAttribute("data-grade")) { state.grade = button.getAttribute("data-grade"); }
        else if (button.hasAttribute("data-flag")) { state.flags ^= +button.getAttribute("data-flag"); }
        else if (button.hasAttribute("data-clear")) { state = { words: [], grade: "", flags: 0 }; box.value = ""; box.focus(); }
        else { return; }
        mark();
        draw();
      });
      root.querySelector(".sp-seg").addEventListener("keydown", function (event) {
        var step = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[event.key];
        if (!step) { return; }
        var all = Array.prototype.slice.call(this.querySelectorAll("button"));
        var next = all[(all.indexOf(document.activeElement) + step + all.length) % all.length];
        event.preventDefault();
        next.focus();
        next.click();
      });
      mark();
    }

    // Menu and buttons: smooth scroll, and open the right sign-in tab.
    if (!window.__spHomeLinks) {
      window.__spHomeLinks = true;
      document.addEventListener("click", function (event) {
        var link = event.target.closest && event.target.closest('.sp-home a[href^="#sp-"]');
        if (!link) { return; }
        if (link.hasAttribute("data-auth")) { pickAuth(link.getAttribute("data-auth")); }
        if (goTo(link.getAttribute("href").slice(1))) { event.preventDefault(); }
        if (link.hasAttribute("data-focus") && window.matchMedia("(hover: hover)").matches) {
          var field = document.querySelector("#sp-finder input");
          if (field) { field.focus({ preventScroll: true }); }
        }
      });
    }

    // Demo cards play once, when they come into view. Everything is visible
    // without this: the hidden starting state needs the "sp-js" class.
    var shows = document.querySelectorAll(".sp-home [data-show]");
    if (!calm && "IntersectionObserver" in window) {
      home.classList.add("sp-js");
      var watch = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) { entry.target.classList.add("is-in"); watch.unobserve(entry.target); }
        });
      }, { threshold: 0.3 });
      shows.forEach(function (node) { watch.observe(node); });
      window.setTimeout(function () { shows.forEach(function (node) { node.classList.add("is-safe"); }); }, 12000);
    }
    return true;
  }

  var tries = 0;
  (function wait() { if (!start() && tries++ < 150) { window.setTimeout(wait, 80); } })();
})();
"""


# ------------------------------------------------------------
# Menu, headline and the sections under the finder
# ------------------------------------------------------------

def top_html(rows, logo, th):
    """Menu, headline and finder."""

    return (
        '<div class="sp-home" id="sp-home">'
        f"{pathway_lines()}"
        '<header class="sp-home-menu sp-i18n">'
        f'<a class="sp-home-logo" href="#sp-home" target="_self" aria-label="STEM Pathways NYC">{logo_with_picture(logo)}</a>'
        f'<nav aria-label="{th("Main menu")}">'
        f'<a href="#sp-finder" target="_self">{th("Programs")}</a>'
        f'<a href="#sp-inside" target="_self">{th("What is inside")}</a>'
        f'<a href="#sp-questions" target="_self">{th("Questions")}</a>'
        "</nav>"
        f'<a class="sp-home-signin" href="#sp-landing-auth" target="_self" data-auth="in">{th("Sign In")}</a>'
        f'<a class="sp-btn sp-btn-solid" href="#sp-landing-auth" target="_self" data-auth="create">{th("Create Account")}</a>'
        "</header>"
        '<section class="sp-home-hero sp-i18n">'
        f'<h1>{th("Find STEM programs")} <span>{th("you qualify for.")}</span></h1>'
        f'<p class="sp-home-lead">{th("Research, internships, summer programs and scholarships for New York City high school students. See who can apply, what it costs, what it pays and when it is due.")}</p>'
        '<div class="sp-home-actions">'
        f'<a class="sp-btn sp-btn-solid sp-btn-big" href="#sp-finder" target="_self" data-focus>{th("Browse programs")}{ICON_ARROW}</a>'
        f'<a class="sp-btn sp-btn-line sp-btn-big" href="#sp-landing-auth" target="_self" data-auth="create">{th("Create a free account")}</a>'
        "</div>"
        f'<p class="sp-home-fine">{th("Free for students. No account needed to search.")}</p>'
        "</section>"
        f"{finder_html(rows, th)}"
        "</div>"
    )


def hosts_html(rows, th):
    """Names of places that run listed programs, only those really in the list."""

    text = " | ".join(f'{row["name"]} {row["org"]}' for row in rows)
    found = [name for name, needles in KNOWN_HOSTS if any(needle in text for needle in needles)]
    if len(found) < 4:
        return ""
    names = "".join(f"<li>{html.escape(name)}</li>" for name in found)
    return (
        '<section class="sp-hosts" aria-labelledby="sp-hosts-title">'
        f'<p class="sp-i18n" id="sp-hosts-title">{th("The list includes programs at")}</p>'
        f'<ul class="notranslate" translate="no">{names}</ul></section>'
    )


def _deadline_demo(months, th):
    """Every posted deadline as one dot, in its month."""

    if not months:
        return ""
    columns = []
    order = 0
    for label, tones in months:
        dots = ""
        for tone in tones:
            dots += f'<i class="sp-dot sp-opp-{html.escape(tone)}" style="--i:{order}"></i>'
            order += 1
        columns.append(
            f'<div class="sp-dots-month"><div class="sp-dots">{dots}</div>'
            f"<p><b>{len(tones)}</b> <span>{html.escape(label)}</span></p></div>"
        )
    used = {tone for _label, tones in months for tone in tones}
    key = "".join(
        f'<span><i class="sp-dot sp-opp-{tone}"></i>{th(words)}</span>'
        for tone, words in (("soon", "Within 7 days"), ("month", "Within 30 days"), ("later", "Later"))
        if tone in used
    )
    return f'<div><div class="sp-demo-dots">{"".join(columns)}</div><p class="sp-dots-key sp-i18n">{key}</p></div>'


def _tracker_demo(program, th):
    steps = ("Saved", "Planning", "Applying", "Applied", "Decision")
    stops = "".join(
        f'<li style="--i:{index}" class="{"is-done" if index < 2 else "is-now" if index == 2 else ""}">'
        f"<span></span>{th(step)}</li>"
        for index, step in enumerate(steps)
    )
    head = ""
    if program:
        head = (
            '<p class="sp-demo-program">'
            f'<b class="notranslate" translate="no">{html.escape(program["name"])}</b><span>{html.escape(program["when"])}</span></p>'
        )
    return f'<div class="sp-demo-track">{head}<ol class="sp-stops sp-i18n">{stops}</ol></div>'


def _pay_demo(pay, th):
    if not pay:
        return ""
    major, careers = pay
    top = max(amount for _name, amount in careers) or 1
    bars = "".join(
        f'<li style="--i:{index};--w:{max(8, round(100 * amount / top))}%"><span>{html.escape(name)}</span>'
        f"<b>${amount:,}</b><i></i></li>"
        for index, (name, amount) in enumerate(careers)
    )
    return f'<div class="sp-demo-pay"><p>{html.escape(major)}</p><ul>{bars}</ul></div>'


def _college_demo(colleges, th):
    if not colleges:
        return ""
    lines = "".join(
        f'<tr style="--i:{index}"><th class="notranslate" scope="row" translate="no">{html.escape(name)}</th><td>{rate:g}%</td><td>${cost:,}</td></tr>'
        for index, (name, rate, cost) in enumerate(colleges)
    )
    return (
        '<table class="sp-demo-colleges"><thead class="sp-i18n"><tr>'
        f'<th scope="col">{th("College")}</th><th scope="col">{th("Admitted")}</th><th scope="col">{th("Average net price")}</th>'
        f"</tr></thead><tbody>{lines}</tbody></table>"
    )


def inside_html(counts, months, tracked, pay, colleges, th):
    """What else a student gets, each shown with the site's own data."""

    cards = (
        (
            _deadline_demo(months, th),
            "See when everything is due",
            "Each dot is a program with a posted deadline. Add any date to your calendar in one tap.",
        ),
        (
            _tracker_demo(tracked, th),
            "Track every application",
            "Set a status for each program and keep notes on essays, recommendations and next steps.",
        ),
        (
            _pay_demo(pay, th),
            "See what a major pays",
            "Rate what you like. Get majors that fit, the jobs they lead to and the median pay for each job.",
        ),
        (
            _college_demo(colleges, th),
            "Compare colleges by major",
            "Pick up to three majors. Colleges are ranked by how strong they are in those majors.",
        ),
    )
    cards_html = "".join(
        f'<article class="sp-inside-card" data-show><div class="sp-inside-demo">{demo}</div>'
        f'<div class="sp-inside-copy sp-i18n"><h3>{th(title)}</h3><p>{th(copy)}</p></div></article>'
        for demo, title, copy in cards
        if demo
    )
    return (
        '<section class="sp-inside" id="sp-inside">'
        f'<div class="sp-section-head sp-i18n"><h2>{th("Keep your whole plan in one place.")}</h2>'
        f'<p>{th("{colleges} colleges, {careers} careers and {majors} majors are here too.", **counts)}</p></div>'
        f'<div class="sp-inside-grid">{cards_html}</div></section>'
    )


QUESTIONS = (
    (
        "Is it free?",
        "Yes. The site is free for students. Some programs charge a fee, and each listing shows the cost.",
    ),
    (
        "Who is it for?",
        "New York City high school students in grades 9 to 12, and the parents and counselors who help them.",
    ),
    (
        "Do I need an account?",
        "Not to search on this page. A free account opens every listing and saves your programs, deadlines and notes.",
    ),
    (
        "Where do the dates come from?",
        "From each program's official page. Programs change their dates, so check the official site before you apply.",
    ),
    (
        "What do the stars mean?",
        "How hard a program is to get into. Five stars is the hardest. Some acceptance rates are estimates, and those are marked.",
    ),
)


def questions_html(th):
    items = "".join(
        f"<details><summary>{th(question)}</summary><p>{th(answer)}</p></details>"
        for question, answer in QUESTIONS
    )
    return (
        '<section class="sp-questions sp-i18n" id="sp-questions">'
        f'<div class="sp-section-head"><h2>{th("Questions")}</h2></div>{items}</section>'
    )


def below_html(rows, counts, months, tracked, pay, colleges, th):
    return (
        '<div class="sp-home sp-home-below">'
        + hosts_html(rows, th)
        + inside_html(counts, months, tracked, pay, colleges, th)
        + questions_html(th)
        + "</div>"
    )


def account_html(th):
    """Beside the sign-in box: why an account helps, as three stops on a line."""

    steps = (
        "Add your grade and borough",
        "Save the programs open to you",
        "Apply before each one is due",
    )
    stops = "".join(
        f'<li style="--i:{index}"><span></span>{th(step)}</li>' for index, step in enumerate(steps)
    )
    return (
        '<div class="sp-home sp-account sp-i18n" id="sp-landing-auth">'
        f'<h2>{th("Save what you find.")}</h2>'
        f'<p>{th("A free account keeps your programs, deadlines and notes together.")}</p>'
        f'<ol class="sp-stops sp-stops-down" data-show>{stops}</ol></div>'
    )


def footer_html(logo, th):
    return (
        '<footer class="sp-home sp-home-foot sp-i18n">'
        f"{logo_with_picture(logo)}"
        f'<p>{th("Free for New York City high school students. Dates and rules can change, so confirm them on each program\'s official site.")}</p>'
        "</footer>"
    )
