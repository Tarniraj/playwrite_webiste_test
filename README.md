# Playwright Python Automation

1. This project contains Playwright tests written in Python using pytest.
2. Test website: https://the-internet.herokuapp.com/
3. Make sure Python and uv are installed.
4. Create a virtual environment using: `uv venv`
5. Install dependencies using: `uv pip install pytest playwright pytest-playwright`
6. Install Playwright browsers using: `uv run playwright install`
7. Test files are stored in `test_heroku.py`.
8. Run all tests using: `uv run pytest -v`
9. Run tests with the browser visible using: `uv run pytest -v --headed`
10. Run a specific test using: `uv run pytest -v test_heroku.py::test_valid_login`
11. TC01 validates successful login.
12. TC02 validates checkbox selection and deselection.
13. TC03 validates dropdown selection.
14. TC04 validates JavaScript alerts.
15. TC05 validates dynamic controls.
16. Additional tests cover locators, dialogs, file upload, frames and windows.
17. Other tests cover hover, keyboard actions, tables and authentication.
18. Playwright automatically waits for many web elements before performing actions.
19. Pytest provides test execution, fixtures and test reporting.
20. This project is intended for learning and practicing Playwright automation.
