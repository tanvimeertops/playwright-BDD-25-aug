from behave import given,when,then 



@given("user is on saas login page")
def step_open_login_page(context):
    context.page.goto("https://www.saucedemo.com/")

@when("user enters username")
def step_enter_username(context):
    context.page.locator('[data-test="username"]').fill('standard_user')

@when("user enters password")
def step_enter_password(context):
    context.page.locator('[data-test="password"]').fill('secret_sauce')
@when("user clicks login button")
def step_click_login(context):
    context.page.locator('[data-test="login-button"]').click()
@then("user should be logged in successfully")
def step_check_successfull_login(context):
   assert context.page.url=="https://www.saucedemo.com/inventory.html"

@then("user should see username required error")
def step_check_login_without_username(context):
    error=context.page.locator('[data-test="error"]').text_content()
    print(f"error is {error}")
    assert "Username is required" in error

@then('user should see password required error')
def step_check_login_without_password(context):
    error=context.page.locator('[data-test="error"]').text_content()
    print(f"error is {error}")
    assert "Password is required" in error