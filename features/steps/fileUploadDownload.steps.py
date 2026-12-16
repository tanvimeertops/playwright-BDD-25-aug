from behave import given,when,then 

@given("I navigate to upload page")
def navigate_to_upload_page(context):
    context.page.goto("https://practice.expandtesting.com/upload")

@when("I upload a file")
def upload_file(context):
    context.page.set_input_files('#fileInput','D:/N+/OSI.txt')

@when("I click on upload button")
def click_upload_button(context):
    context.page.click('#fileSubmit')

@then("File should be uploaded successfully")
def step_file_uploaded_successfully(context):
    header=context.page.locator('h1').text_content()
    assert header=="File Uploaded!"

@then("Uploaded file name should be displayed")
def step_uploaded_file_name_displayed(context):
    file_name=context.page.locator('#uploaded-files').text_content()
    assert "OSI" in file_name