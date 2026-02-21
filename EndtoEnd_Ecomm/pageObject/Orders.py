class Orders:

    def __init__(self, page):
        self.page = page

    def vieworder(self,orderid):
        self.page.locator("button[routerlink ='/dashboard/myorders']").click()
        history = self.page.locator("tr").filter(has_text=orderid)
        history.get_by_role("button", name="View").click()

    def validatemsg(self):
        tagline = self.page.locator(".tagline").text_content()
        assert (tagline, "Thank you for Shopping With Us")