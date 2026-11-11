from app import greet


def test_greet():
    assert greet() == "Hello! Welcome to CI/CD using Docker and GitHub."
