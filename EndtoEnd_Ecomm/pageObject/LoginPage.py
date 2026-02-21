
class LoginPage:
    def __init__(self,page):
        self.page=page
        pass



    def navigateToUrl(self):
        self.page.goto("https://rahulshettyacademy.com/client/")


    def logintoUrl(self,email,password):
        self.page.get_by_placeholder("email@example.com").fill(email)
        self.page.locator("#userPassword").fill(password)
        self.page.locator("#login").click()

