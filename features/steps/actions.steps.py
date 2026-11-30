from behave import given,when,then 

@given('I navigate to the hover page')
def step_navigate_hover(context):
    context.page.goto("https://practice.expandtesting.com/hovers")

@given("I navigate to the context menu page")
def steps_navigate_context_menu(context):
    context.page.goto("https://practice.expandtesting.com/context-menu")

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