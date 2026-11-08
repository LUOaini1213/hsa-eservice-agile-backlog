"""Step definitions binding features/executable/*.feature to the prototype.

Rule for this file (checked by tools/check_harness.py): every @then step must
make an assertion, either with `assert` or Playwright's `expect`.
"""
from __future__ import annotations

import re

from playwright.sync_api import Page, expect
from pytest_bdd import given, parsers, scenarios, then, when

scenarios("checker_questions.feature")
scenarios("checker_result.feature")
scenarios("checker_trust.feature")

ALLOWED_SOURCE_PREFIXES = (
    "https://www.hsa.gov.sg/",
    "https://selfhelp.hsa.gov.sg/",
    "https://go.gov.sg/",
    "https://isomer-user-content.by.gov.sg/",
)


# ----------------------------------------------------------------- helpers --

def _heading(page: Page):
    return page.locator("#qh")


def _rows(datatable):
    header, *rows = datatable
    assert [h.strip() for h in header] == ["question", "answer"], f"unexpected table header {header}"
    return [(q.strip(), [a.strip() for a in ans.split(";")]) for q, ans in rows]


def _option(page: Page, label: str):
    return page.locator("form .opt").filter(has=page.get_by_text(label, exact=True)).locator("input")


def _section(page: Page, title: str):
    return page.locator("section.card").filter(has=page.locator("h3", has_text=title))


def _expect_question(page: Page, fragment: str):
    expect(_heading(page)).to_contain_text(fragment)


# ------------------------------------------------------------------ given --

@given("the checker is open")
def open_checker(page: Page, prototype_url: str):
    page.goto(prototype_url)
    expect(_heading(page)).to_be_visible()


# ------------------------------------------------------------------- when --

@when("I answer these questions in order:")
def answer_in_order(page: Page, ctx, datatable):
    for question, answers in _rows(datatable):
        _expect_question(page, question)
        for label in answers:
            _option(page, label).check()
        page.get_by_role("button", name="Continue").click()
        ctx["questions_answered"] += 1


@when("I answer these questions using only the keyboard:")
def answer_with_keyboard(page: Page, ctx, datatable):
    for question, answers in _rows(datatable):
        _expect_question(page, question)
        expect(_heading(page)).to_be_focused()
        for label in answers:
            target_id = _option(page, label).get_attribute("id")
            for _ in range(30):
                page.keyboard.press("Tab")
                active = page.evaluate("document.activeElement && document.activeElement.name")
                if active and page.evaluate("document.activeElement.type") in ("radio", "checkbox"):
                    break
            # Inside a radio group the arrow keys move the selection; checkboxes are tabbed through.
            for _ in range(10):
                if page.evaluate("document.activeElement.id") == target_id:
                    break
                kind = page.evaluate("document.activeElement.type")
                page.keyboard.press("ArrowDown" if kind == "radio" else "Tab")
            assert page.evaluate("document.activeElement.id") == target_id, f"could not reach {label!r} by keyboard"
            if page.evaluate("document.activeElement.type") == "checkbox" or not page.evaluate("document.activeElement.checked"):
                page.keyboard.press("Space")
        for _ in range(15):
            if page.evaluate("document.activeElement.textContent") == "Continue":
                break
            page.keyboard.press("Tab")
        page.keyboard.press("Enter")
        ctx["questions_answered"] += 1


@when("I continue without choosing an option")
def continue_empty(page: Page):
    page.get_by_role("button", name="Continue").click()


@when(parsers.parse('I tick "{label}"'))
def tick(page: Page, label: str):
    _option(page, label).click()


@when("I go back")
def go_back(page: Page):
    page.get_by_role("button", name="Back").click()


@when(parsers.parse('I press "{name}"'))
def press(page: Page, name: str):
    page.get_by_role("button", name=name).click()


# ------------------------------------------------------------------- then --

@then(parsers.parse("I see the result page after {n:d} questions"))
def result_after(page: Page, ctx, n: int):
    expect(page.locator("#rh")).to_have_text("What applies to you")
    assert ctx["questions_answered"] == n, f"answered {ctx['questions_answered']} questions, expected {n}"


@then(parsers.parse('the counter reads "{text}"'))
def counter_reads(page: Page, text: str):
    expect(page.locator(".counter")).to_have_text(text)


@then(parsers.parse('I see the error "{text}"'))
def error_shown(page: Page, text: str):
    expect(page.locator("#err")).to_be_visible()
    expect(page.locator("#err")).to_have_text(text)


@then("the error is announced to assistive technology")
def error_announced(page: Page):
    expect(page.locator("#err")).to_have_attribute("role", "alert")
    expect(page.locator("form input").first).to_be_focused()


@then(parsers.parse('I am still on the question containing "{fragment}"'))
def still_on_question(page: Page, fragment: str):
    expect(_heading(page)).to_contain_text(fragment)


@then(parsers.parse('"{label}" is ticked'))
def is_ticked(page: Page, label: str):
    expect(_option(page, label)).to_be_checked()


@then(parsers.parse('"{label}" is not ticked'))
def is_not_ticked(page: Page, label: str):
    expect(_option(page, label)).not_to_be_checked()


@then(parsers.parse('the registration section says "{text}"'))
def registration_says(page: Page, text: str):
    expect(_section(page, "2. Product registration")).to_contain_text(text)


@then(parsers.parse('the licence section says "{text}"'))
def licence_says(page: Page, text: str):
    expect(_section(page, "1. Dealer's licences")).to_contain_text(text)


@then(parsers.parse('"Do this first" says "{text}"'))
def blocker_says(page: Page, text: str):
    expect(page.locator("section.blocker")).to_contain_text(text)


@then(parsers.parse('the result links to "{name}"'))
def result_links(page: Page, name: str):
    link = page.get_by_role("link", name=name, exact=True)
    expect(link).to_have_count(1)
    assert link.get_attribute("href").startswith(ALLOWED_SOURCE_PREFIXES)


@then("keyboard focus is on the question heading")
def focus_question(page: Page):
    expect(_heading(page)).to_be_focused()


@then("keyboard focus is on the result heading")
def focus_result(page: Page):
    expect(page.locator("#rh")).to_be_focused()


@then("the dealer's licences are:")
def licences_are(page: Page, datatable):
    header, *rows = datatable
    assert header == ["licence", "fee"]
    shown = [t.split(" (new or annual renewal)")[0] for t in _section(page, "1. Dealer's licences").locator("p.strong").all_inner_texts()]
    assert shown == [f"{name}: {fee}" for name, fee in rows], shown


@then("no dealer's licence is listed")
def no_licence(page: Page):
    section = _section(page, "1. Dealer's licences")
    expect(section.locator("p.strong")).to_have_count(0)
    expect(section).to_contain_text("No dealer's licence for these activities.")


@then(parsers.parse('the recommended route is "{route}"'))
def route_is(page: Page, route: str):
    expect(_section(page, "2. Product registration").locator("p.strong")).to_have_text(f"Fastest route you appear to qualify for: {route}")


@then(parsers.parse('the route fees read "{text}"'))
def route_fees(page: Page, text: str):
    para = _section(page, "2. Product registration").locator("p", has_text="HSA fees:")
    assert para.inner_text().startswith(text), para.inner_text()


@then(parsers.parse('the indicative first-year fees are "{amount}"'))
def total_fees(page: Page, amount: str):
    text = page.locator("p.summary").inner_text()
    m = re.match(r"Indicative first-year HSA fees for this path: (\$[\d,]+) ", text)
    assert m and m.group(1) == amount, text


@then(parsers.parse("the document checklist has {n:d} items"))
def documents(page: Page, n: int):
    expect(page.locator("ul.check > li")).to_have_count(n)


@then(parsers.parse('the access steps mention "{text}"'))
def access(page: Page, text: str):
    expect(_section(page, "3. Getting access to SHARE")).to_contain_text(text)


@then(parsers.parse('I see a warning containing "{text}"'))
def warning_present(page: Page, text: str):
    expect(page.locator("section.warn li", has_text=text)).to_have_count(1)


@then(parsers.parse('I do not see a warning containing "{text}"'))
def warning_absent(page: Page, text: str):
    expect(page.locator("#rh")).to_be_visible()
    expect(page.locator("section.warn li", has_text=text)).to_have_count(0)


@then(parsers.parse('the notice says "{text}"'))
def notice_says(page: Page, text: str):
    expect(page.locator(".notice strong")).to_have_text(text)


@then(parsers.parse('the notice shows the as-at date "{date}"'))
def notice_date(page: Page, date: str):
    expect(page.locator("#asat")).to_have_text(date)


@then(parsers.parse("the result has at least {n:d} source links"))
def source_count(page: Page, n: int):
    count = page.locator("a.src").count()
    assert count >= n, f"{count} source links"


@then("every source link points to an HSA or gov.sg address and opens in a new tab")
def source_links_ok(page: Page):
    links = page.locator("a.src")
    assert links.count() > 0
    for i in range(links.count()):
        a = links.nth(i)
        assert a.get_attribute("href").startswith(ALLOWED_SOURCE_PREFIXES), a.get_attribute("href")
        assert a.get_attribute("target") == "_blank"
        assert "noopener" in (a.get_attribute("rel") or "")


@then("the browser print dialog is requested")
def print_requested(page: Page):
    assert page.evaluate("window.__printRequests") == 1


@then(parsers.parse('the copied text contains "{text}"'))
def copied(page: Page, text: str):
    expect(page.get_by_role("button", name="Copied")).to_be_visible()
    clip = page.evaluate("navigator.clipboard.readText()")
    assert text in clip, clip[:200]
