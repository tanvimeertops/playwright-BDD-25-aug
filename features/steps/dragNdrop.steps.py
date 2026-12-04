from behave import given,when,then 

@given("I navigate to drag and drop page")
def steps_navigate_drag_drop(context):
    context.page.goto("https://practice.expandtesting.com/drag-and-drop")

@given("I navigate to drag drop circles page")
def steps_navigate_drag_drop_circles(context):
    context.page.goto("https://practice.expandtesting.com/drag-and-drop-circles")

@when("I drag box A to box B")
def steps_drag_box_A_to_B(context):
    source=context.page.locator("#column-a")
    target=context.page.locator("#column-b")
    source.drag_to(target)

@then("Box A header should change to B")
def steps_verify_box_A_header(context):
    header_text=context.page.locator("#column-a").inner_text()
    # print(f'header_text : {header_text}')
    assert "B" in header_text


@when("I drag red circle into target")
def steps_drag_red_circle_into_target(context):
    source=context.page.locator(".red")
    target=context.page.locator("#target")
    source.drag_to(target)

@when("I drag green circle into target")
def steps_drag_green_circle_into_target(context):
    source=context.page.locator(".green")
    target=context.page.locator("#target")
    source.drag_to(target)

@when("I drag blue circle into target")
def steps_drag_blue_circle_into_target(context):
    source=context.page.locator(".blue")
    target=context.page.locator("#target")
    source.drag_to(target)

@then("All circles should be inside target box")
def steps_verify_all_circles_inside_target(context):
    assert context.page.locator("#target .red").is_visible()
    assert context.page.locator("#target .green").is_visible()
    assert context.page.locator("#target .blue").is_visible()
    
