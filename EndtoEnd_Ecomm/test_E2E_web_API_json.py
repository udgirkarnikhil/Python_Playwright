import json
import pytest
from playwright.sync_api import Playwright
from pageObject.LoginPage import LoginPage
from pageObject.Orders import Orders
from EndtoEnd_Ecomm.utils.Api_BasewithJson import API

with open("EndtoEnd_Ecomm/credentials/userdata.json") as f:
    usercred1 = json.load(f)
    testdata = usercred1["usercred"]


@pytest.mark.parametrize('usercredentials', testdata)
def test_e2e(playwright: Playwright, usercredentials,setbrowser):

    email=usercredentials["email"]
    password=usercredentials["password"]

    #Place order with API
    A_utils = API()
    orderid = A_utils.getOrder(playwright, usercredentials)
    #Login
    lp = LoginPage(setbrowser)
    lp.navigateToUrl()
    lp.logintoUrl(email,password)
    #navigate & view Orders
    od = Orders(setbrowser)
    od.vieworder(orderid)
    #validate the message
    od.validatemsg()


