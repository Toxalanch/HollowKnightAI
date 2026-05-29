import main

def test_main_hello():
    result = main.return_hello_world()
    assert result == "Hello, World!"