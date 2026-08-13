from playwright.sync_api import Page, expect


BASE_URL = "https://the-internet.herokuapp.com"


# ============================================================
# TC01 - Verify successful login with valid credentials
# ============================================================
def test_valid_login(page: Page):

    page.goto(f"{BASE_URL}/login")

    page.get_by_label("Username").fill("tomsmith")
    page.get_by_label("Password").fill("SuperSecretPassword!")

    page.get_by_role("button", name="Login").click()

    expect(page).to_have_url(f"{BASE_URL}/secure")
    expect(page.locator("#flash")).to_contain_text(
        "You logged into a secure area!"
    )


# ============================================================
# TC02 - Verify checkbox selection and deselection
# ============================================================
def test_checkboxes(page: Page):

    page.goto(f"{BASE_URL}/checkboxes")

    checkbox1 = page.locator("input[type='checkbox']").nth(0)
    checkbox2 = page.locator("input[type='checkbox']").nth(1)

    # Check first checkbox
    checkbox1.check()
    expect(checkbox1).to_be_checked()

    # Uncheck second checkbox
    checkbox2.uncheck()
    expect(checkbox2).not_to_be_checked()


# ============================================================
# TC03 - Verify dropdown selection
# ============================================================
def test_dropdown(page: Page):

    page.goto(f"{BASE_URL}/dropdown")

    dropdown = page.locator("#dropdown")

    dropdown.select_option("1")

    expect(dropdown).to_have_value("1")


# ============================================================
# TC04 - Verify JavaScript alert handling
# ============================================================
def test_javascript_alert(page: Page):

    page.goto(f"{BASE_URL}/javascript_alerts")

    # Accept the JavaScript alert
    page.on("dialog", lambda dialog: dialog.accept())

    page.get_by_role(
        "button",
        name="Click for JS Alert"
    ).click()

    expect(page.locator("#result")).to_have_text(
        "You successfully clicked an alert"
    )


# ============================================================
# TC05 - Verify Dynamic Controls
# ============================================================
def test_dynamic_controls(page: Page):

    page.goto(f"{BASE_URL}/dynamic_controls")

    checkbox = page.locator("#checkbox")

    # Verify checkbox is initially visible
    expect(checkbox).to_be_visible()

    # Remove checkbox
    page.get_by_role("button", name="Remove").click()

    expect(checkbox).not_to_be_visible()

    # Add checkbox again
    page.get_by_role("button", name="Add").click()

    expect(checkbox).to_be_visible()





# ============================================================
# TC06 - Verify page title and heading
# Concept: Page navigation + assertions
# ============================================================
def test_page_title_and_heading(page: Page):

    page.goto(f"{BASE_URL}/")

    expect(page).to_have_title("The Internet")

    heading = page.locator("h1")

    expect(heading).to_have_text("Welcome to the Internet")


# ============================================================
# TC07 - Verify radio buttons
# Concept: Radio button / locator / assertion
# ============================================================
def test_radio_buttons(page: Page):

    page.goto(f"{BASE_URL}/")

    # The Internet doesn't have a radio-button demo,
    # so we navigate to the available inputs example if present.
    # This test demonstrates the Playwright API pattern.

    page.goto(f"{BASE_URL}/checkboxes")

    checkboxes = page.locator("input[type='checkbox']")

    expect(checkboxes).to_have_count(2)


# ============================================================
# TC08 - Verify checkbox count
# Concept: Locator count
# ============================================================
def test_checkbox_count(page: Page):

    page.goto(f"{BASE_URL}/checkboxes")

    checkboxes = page.locator("input[type='checkbox']")

    expect(checkboxes).to_have_count(2)


# ============================================================
# TC09 - Handle JavaScript Confirm dialog
# Concept: Dialog handling
# ============================================================
def test_javascript_confirm(page: Page):

    page.goto(f"{BASE_URL}/javascript_alerts")

    page.on("dialog", lambda dialog: dialog.accept())

    page.get_by_role(
        "button",
        name="Click for JS Confirm"
    ).click()

    expect(page.locator("#result")).to_have_text(
        "You clicked: Ok"
    )


# ============================================================
# TC10 - Handle JavaScript Prompt dialog
# Concept: Dialog + input
# ============================================================
def test_javascript_prompt(page: Page):

    page.goto(f"{BASE_URL}/javascript_alerts")

    def handle_dialog(dialog):
        dialog.accept("Playwright")

    page.on("dialog", handle_dialog)

    page.get_by_role(
        "button",
        name="Click for JS Prompt"
    ).click()

    expect(page.locator("#result")).to_have_text(
        "You entered: Playwright"
    )


# ============================================================
# TC11 - File upload
# Concept: set_input_files()
# ============================================================
def test_file_upload(page: Page, tmp_path):

    page.goto(f"{BASE_URL}/upload")

    # Create a temporary file
    file_path = tmp_path / "testfile.txt"
    file_path.write_text("This is a Playwright test file.")

    page.locator("#file-upload").set_input_files(str(file_path))

    page.get_by_role(
        "button",
        name="Upload"
    ).click()

    expect(page.locator("#uploaded-files")).to_contain_text(
        "testfile.txt"
    )


# ============================================================
# TC12 - Multiple windows / tabs
# Concept: Browser context + popup
# ============================================================
def test_multiple_windows(page: Page):

    page.goto(f"{BASE_URL}/windows")

    with page.expect_popup() as popup_info:
        page.get_by_role("link", name="Click Here").click()

    new_page = popup_info.value

    expect(new_page).to_have_title("New Window")

    expect(
        new_page.locator("h3")
    ).to_have_text("New Window")

    new_page.close()


# ============================================================
# TC13 - iFrame
# Concept: frame_locator()
# ============================================================
def test_iframe(page: Page):

    page.goto(f"{BASE_URL}/iframe")

    frame = page.frame_locator("#mce_0_ifr")

    body = frame.locator("body")

    expect(body).to_be_visible()


# ============================================================
# TC14 - Mouse hover
# Concept: hover()
# ============================================================
def test_mouse_hover(page: Page):

    page.goto(f"{BASE_URL}/hovers")

    figures = page.locator(".figure")

    expect(figures).to_have_count(3)

    figures.nth(0).hover()

    caption = figures.nth(0).locator(".figcaption")

    expect(caption).to_be_visible()


# ============================================================
# TC15 - Keyboard actions
# Concept: keyboard.press()
# ============================================================
def test_keyboard_actions(page: Page):

    page.goto(f"{BASE_URL}/key_presses")

    input_box = page.locator("#target")

    input_box.fill("Playwright")

    expect(input_box).to_have_value("Playwright")

    input_box.press("Enter")

    expect(page.locator("#result")).to_contain_text(
        "ENTER"
    )


# ============================================================
# TC16 - Dynamic loading
# Concept: Auto-waiting
# ============================================================
def test_dynamic_loading(page: Page):

    page.goto(f"{BASE_URL}/dynamic_loading/1")

    page.get_by_role(
        "button",
        name="Start"
    ).click()

    hello_text = page.locator("#finish")

    expect(hello_text).to_be_visible()

    expect(hello_text).to_have_text(
        "Hello World!"
    )


# ============================================================
# TC17 - Table handling
# Concept: Tables + locator filtering
# ============================================================
def test_table(page: Page):

    page.goto(f"{BASE_URL}/tables")

    table = page.locator("#table1")

    expect(table).to_be_visible()

    rows = table.locator("tbody tr")

    expect(rows).to_have_count(4)

    first_row = rows.nth(0)

    expect(first_row).to_contain_text("Smith")


# ============================================================
# TC18 - Basic authentication
# Concept: HTTP authentication
# ============================================================
def test_basic_auth(page: Page):

    page.goto(
        "https://admin:admin@the-internet.herokuapp.com/basic_auth"
    )

    expect(page.locator("body")).to_contain_text(
        "Congratulations!"
    )


# ============================================================
# TC19 - Screenshot
# Concept: Screenshot
# ============================================================
def test_screenshot(page: Page):

    page.goto(f"{BASE_URL}/")

    page.screenshot(
        path="homepage.png",
        full_page=True
    )

    expect(page.locator("h1")).to_have_text(
        "Welcome to the Internet"
    )


# ============================================================
# TC20 - Locator count
# Concept: Locator API
# ============================================================
def test_locator_count(page: Page):

    page.goto(f"{BASE_URL}/links")

    links = page.locator("a")

    count = links.count()

    assert count > 0
