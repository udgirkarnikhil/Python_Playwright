from playwright.sync_api import Playwright

class API:

    orderPayload={
    "orders": [
        {
            "country": "India",
            "productOrderedId": "6960eac0c941646b7a8b3e68"
        }
    ]
}

    def getToken(self,playwright:Playwright,usercredentials):
        email=usercredentials["email"]
        password=usercredentials["password"]
        baseuri=playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response= baseuri.post("/api/ecom/auth/login",
                    data={"userEmail": email, "userPassword": password},
                     )
        assert response.ok
        responseBody=response.json()
        print(responseBody["token"])
        return responseBody["token"]


    def getOrder(self,playwright:Playwright,usercredentials):
        token=self.getToken(playwright,usercredentials)
        baseuri=playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response= baseuri.post("/api/ecom/order/create-order",
                               data=self.orderPayload,
                               headers={"Content-Type": "application/json",
                               "Authorization" : token})
        print(response.json())
        responseBody=response.json()
        orderId=responseBody["orders"][0]
        print(orderId)
        return orderId






