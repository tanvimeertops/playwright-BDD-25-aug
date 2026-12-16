from behave import given,when,then 

@given("I navigate to the iframe page")
def navigate_to_iframe_page(context):
    context.page.goto("https://demoqa.com/frames")

@when("I enter text inside the iframe")
def enter_text_inside_iframe(context):
    context.frame=context.page.frame_locator("#frame1")
    # context.frame.locator("#tinymce").fill("welcome to Tops")

@then("I should see the text entered") 
def step_see_text_entered(context):
    text=context.frame.locator("#sampleHeading").text_content()
    assert "sample" in text  

@given("I navigate to the windows page")
def navigate_to_windows_page(context):
    context.page.goto("https://practice.expandtesting.com/windows")

@when('I click on the "Click Here" link')
def click_on_click_here_link(context):
    context.page.get_by_text("Click Here").click()
    context.new_page=context.page.context.pages[-1]
    #-1 latest page opened
    #0 first page opened
    #1 second page opened
    

@then("I should switch to new window and validate content")
def step_switch_to_new_window_and_validate_content(context):
    context.new_page.wait_for_load_state()
    header=context.new_page.locator('h1').text_content()
    assert "new window" in header.lower()

@then("I close the child window and switch back to parent")
def step_close_child_window_and_switch_back_to_parent(context):
    context.new_page.close()
    context.page.bring_to_front()
    assert "/windows" in context.page.url