class RequestLogMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        # get_response is the nextmiddlewareor view
    def __call__(self, request):
        #code before view (request phase)
        print("requested path:", request.path)

        response = self.get_response(request)
        #call the next middleware/view

        #code after view(Response phase)
        print("Response Status Code:",response.status_code)

        return response