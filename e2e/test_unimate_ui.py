import re

from playwright.sync_api import Page, expect


def _open_app(page: Page, server_url: str) -> None:
    """Open UniMate AI and wait for the React root UI to finish mounting."""
    page.goto(server_url, wait_until="domcontentloaded")
    expect(page.get_by_role("heading", name="UniMate AI", exact=True)).to_be_visible(timeout=20000)


def test_app_loads_and_tabs_navigate(page: Page, server_url: str) -> None:
    """Verify landing state and navigation across all top-level tabs."""
    _open_app(page, server_url)

    expect(page).to_have_title(re.compile(r"UniMate AI"))
    expect(page.get_by_text("RAG Grounded")).to_be_visible()
    expect(page.get_by_text("Mahima Kumari")).to_be_visible()

    # Dashboard tab
    page.locator("nav").get_by_role("button", name="Dashboard").click()
    expect(page.get_by_role("heading", name="Welcome back, Mahima!")).to_be_visible()
    expect(page.get_by_role("heading", name="Upcoming Academic Deadlines")).to_be_visible()
    expect(page.get_by_role("heading", name="Official Notices & Circulars")).to_be_visible()

    # Notices tab
    page.locator("nav").get_by_role("button", name=re.compile(r"^Notices")).click()
    expect(page.get_by_role("heading", name="Smart Notice & Circular Board")).to_be_visible()

    # Study Assistant tab
    page.locator("nav").get_by_role("button", name="Study Assistant").click()
    expect(page.get_by_role("heading", name="AI Study Assistant & Exam Practice")).to_be_visible()

    # Admin Portal tab (gated for student role)
    page.locator("nav").get_by_role("button", name="Admin Portal").click()
    expect(page.get_by_role("heading", name="Administrator Access Required")).to_be_visible()


def test_chat_grounded_answer_and_citation_modal(page: Page, server_url: str) -> None:
    """Verify asking a policy question yields a grounded answer with an inspectable citation."""
    _open_app(page, server_url)

    page.get_by_role("button", name="New Conversation").click()
    page.get_by_role("button", name="Attendance threshold?").click()

    expect(page.get_by_text("Strong Evidence").first).to_be_visible(timeout=15000)
    expect(page.get_by_text("75%").first).to_be_visible()

    # Open the first verified citation modal
    citation_btn = page.locator("button", has_text=re.compile(r"p\.\d+")).first
    expect(citation_btn).to_be_visible()
    citation_btn.click()

    expect(page.get_by_role("heading", name="Verified Source Citation")).to_be_visible()
    expect(page.get_by_text("Verifiable Evidence Excerpt:")).to_be_visible()
    page.get_by_role("button", name="Close Inspector").click()
    expect(page.get_by_role("heading", name="Verified Source Citation")).to_be_hidden()


def test_chat_insufficient_evidence_refusal(page: Page, server_url: str) -> None:
    """Verify unsupported policy questions return an Insufficient Evidence refusal."""
    _open_app(page, server_url)

    page.get_by_role("button", name="New Conversation").click()
    query_input = page.get_by_placeholder(
        "Ask a question about academic regulations, exams, notices or policies..."
    )
    query_input.fill("What is the university policy on time travel?")
    page.locator("form button[type='submit']").click()

    expect(page.get_by_text("Insufficient Evidence").first).to_be_visible(timeout=15000)


def test_notices_filter_and_search(page: Page, server_url: str) -> None:
    """Verify notices list renders and supports category filtering and keyword search."""
    _open_app(page, server_url)

    page.locator("nav").get_by_role("button", name=re.compile(r"^Notices")).click()
    expect(page.get_by_role("heading", name="Smart Notice & Circular Board")).to_be_visible()
    expect(page.get_by_text("AI Summary:").first).to_be_visible()

    page.get_by_role("button", name=re.compile(r"^examination$", re.I)).click()
    page.wait_for_timeout(150)
    page.get_by_role("button", name=re.compile(r"^all$", re.I)).click()
    page.wait_for_timeout(150)

    search_input = page.get_by_placeholder("Search notices...")
    search_input.fill("Exam")
    page.get_by_role("button", name="Filter", exact=True).click()
    expect(page.get_by_text("AI Summary:").first).to_be_visible()


def test_study_assistant_quiz_and_flashcards(page: Page, server_url: str) -> None:
    """Verify quiz generation, submission scoring, and flashcard flipping."""
    _open_app(page, server_url)

    page.locator("nav").get_by_role("button", name="Study Assistant").click()
    page.get_by_role("button", name="Generate Practice MCQs").click()

    quiz_heading = page.get_by_role("heading", name=re.compile(r"^Topic Quiz:"))
    expect(quiz_heading).to_be_visible(timeout=15000)

    # Select option A on the first question inside the quiz card and submit
    quiz_card = page.locator("div.bg-white", has=quiz_heading)
    quiz_card.locator("button", has=page.locator("span", has_text=re.compile(r"^A$"))).first.click()
    page.get_by_role("button", name="Submit Quiz & Check Answers").click()

    expect(page.get_by_text(re.compile(r"^Score:"))).to_be_visible()
    expect(page.get_by_text("Explanation & Source Proof:").first).to_be_visible()

    # Generate and flip flashcards
    page.get_by_role("button", name="Generate Flashcards").click()
    expect(page.get_by_role("heading", name=re.compile(r"^Flashcards \("))).to_be_visible(timeout=15000)
    first_card = page.get_by_text("Concept / Question").first
    first_card.click()
    expect(page.get_by_text("Answer & Explanation").first).to_be_visible()


def test_admin_portal_auth_and_chunk_inspector(page: Page, server_url: str) -> None:
    """Verify admin login flow unlocks document table and chunk inspector."""
    _open_app(page, server_url)

    page.locator("nav").get_by_role("button", name="Admin Portal").click()
    expect(page.get_by_role("heading", name="Administrator Access Required")).to_be_visible()

    page.get_by_role("button", name="Log In as Administrator").click()
    expect(page.get_by_role("heading", name="Account & Role Authentication")).to_be_visible()

    page.get_by_role("button", name=re.compile(r"Dr\. Priya Mehta \(Admin\)")).click()

    expect(page.get_by_role("heading", name="University Administrator Dashboard")).to_be_visible(timeout=15000)
    expect(page.get_by_role("heading", name="Knowledge-Base Documents")).to_be_visible()

    page.get_by_role("button", name="Inspect Chunks").first.click()
    expect(page.get_by_role("heading", name=re.compile(r"^Inspecting Extracted Chunks"))).to_be_visible(
        timeout=15000
    )
    page.get_by_role("button", name="Close Inspector").click()
    expect(page.get_by_role("heading", name=re.compile(r"^Inspecting Extracted Chunks"))).to_be_hidden()
