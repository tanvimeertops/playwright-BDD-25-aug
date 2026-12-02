from behave import given,when,then 

@given('I navigate to the hover page')
def step_navigate_hover(context):
    context.page.goto("https://practice.expandtesting.com/hovers")

@given("I navigate to the context menu page")
def steps_navigate_context_menu(context):
    context.page.goto("https://practice.expandtesting.com/context-menu")

@given("I navigate to the dropdown page")
def steps_navigate_dropdown(context):
    context.page.goto("https://practice.expandtesting.com/dropdown")

@given("I navigate to the autocomplete page")
def steps_navigate_autocomplete(context):
    context.page.goto("https://practice.expandtesting.com/autocomplete")

@when("I hover over user 1")
def steps_hover_user_1(context):
    context.page.get_by_test_id("img-user-1").hover()

@then('I should see the user name')
def steps_see_username(context):
   username= context.page.get_by_text("name: user1 View profile").text_content()
   print(f'username : {username}')
   assert "name: user1" in username

@when("I right click on the box")
def steps_right_click_box(context):
    context.page.once(
        "dialog",
        lambda dialog: (
            setattr(context,"alert_msg",dialog.message),
             dialog.accept()
        ),
    )

    #right click on box
    context.page.locator("#hot-spot").click(button="right")

@then("I should see the context menu alert")
def steps_see_context_menu_alert(context):
 assert "You selected a context menu" in context.alert_msg

@when("I select option from dropdown")
def steps_select_option_dropdown(context):
    dropdown = context.page.locator("select").first
    dropdown.select_option(label="Option 1")

@then("option should be selected")
def steps_see_selected_option(context):
    dropdown = context.page.locator("select").first
    assert dropdown.input_value() == "1"

@when("I type country name")
def steps_type_country_name(context):
    context.page.locator("#country").fill("India")

@when("I select India from suggestion")
def steps_select_india(context):
    context.page.get_by_text("India").first.click()

@then("India should be selected")
def steps_see_selected_country(context):
    country = context.page.locator("#country").input_value()
    assert country == "India"

