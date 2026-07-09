import argparse
import github_api
import os
import warnings

from dotenv import load_dotenv

def print_horizontal_rule():
    print("-" * 100) # change the number to change how long the HR is


def get_arguments():
    """
    Gets the CLI arguments and returns them in a Namespace.
    """
    parser = argparse.ArgumentParser(description="Get GitHub username to analyze")
    parser.add_argument("--username", required=True, help="GitHub username to analyze")
    parser.add_argument("--token", required=False, help="Optional GitHub token for deeper analyzation")
    args = parser.parse_args()
    return args


def print_repositories(repositories, num_repositories, important_keys):
    """
    Prints the repositories in a formatted way using the important keys.
    """
    for i in range(num_repositories):
        print(f"Repository {i+1}:")
        repo = repositories[i]
        for key in repo:
            if key in important_keys:
                print(f"    {key}: {repo[key]}")
        print_horizontal_rule()


def handle_token_loading(cli_args, dotenv_loaded_successfully):
    """
    Handles the loading of the token from the CLI or .env file.
    """
    if cli_args.token is not None:
        print("Token loaded from CLI successfully.")
    elif dotenv_loaded_successfully:
        cli_args.token = os.environ.get("my_github_key")
        if cli_args.token is not None:
            print(".env file loaded successfully. Token loaded from .env.")
        else:
            warnings.warn(".env file loaded successfully. NO token found in .env file. Running without token.")
    else:
        warnings.warn("NO .env file found and NO token provided from CLI. Running without token. (To provide a token, use the --token flag when running the script.)")


def main():
    print_horizontal_rule()
    #variables
    #get CLI arguments
    args = get_arguments()

    dotenv_loaded_successfully = load_dotenv(".env")

    print(f"Hello, {args.username}! Welcome to GitFinder! Please wait a moment while we get everything ready for you.")
    #token handling
    print("Loading token...")
    handle_token_loading(args, dotenv_loaded_successfully)

    #program start
    print("Starting GitFinder...")
    print_horizontal_rule()

    #get repositories
    print(f"Fetching repositories for {args.username}...\n")
    fetch_repositories_result = github_api.fetch_repositories(username=args.username, token=args.token)

    if fetch_repositories_result["ok"]: # we got the .json data
        repositories = fetch_repositories_result["data"]

        important_keys = [
            "name",
            "description",
            "language",
            "created_at",
            "updated_at",
        ]
        num_repositories = min(5, len(repositories))
        print_repositories(repositories, num_repositories, important_keys)

    elif fetch_repositories_result["error_type"] == "http_error": # the HTTP request failed
        print(f"Failed to get repositories. HTTP status code: {fetch_repositories_result['status_code']}")
    else: # the request failed and it not an HTTP error
        print(fetch_repositories_result["error_message"])


if __name__ == "__main__":
    main()
