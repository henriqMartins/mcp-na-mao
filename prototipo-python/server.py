from jsonrpcserver import method, serve, Success

@method 
def subtract(minuend, subtrahend):
    return Success(minuend - subtrahend)

@method 
def add(a, b):
    return Success(a + b)

@method 
def get_data():
    return Success(["hello", 5])

if __name__ == "__main__":
    serve(port=5000)
