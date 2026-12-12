import requests

def get_github_status():
    response = requests.get("https://api.github.com")
    return format_status(response.status_code)


def format_status(status_code):
    return f"GitHub API status: {status_code}"


if __name__ == "__main__":
    print(get_github_status())
