# Cat Breed Lookup CLI

A Python command-line application that retrieves cat breed information from TheCatAPI.

## Features

- Searches for cat breeds by name
- Retrieves origin, life span, temperament, and description from TheCatAPI
- Handles invalid breed names and API request failures
- Performs multiple searches without restarting the application

## Requirements

- Python 3
- An API key from TheCatAPI

## Installation

Install the required dependencies:

```bash
pip install requests python-dotenv
```

## Configuration

Create a `.env` file in the project directory and add your TheCatAPI API key:

```text
CAT_API_KEY=your_api_key_here
```

The `.env` file is excluded from the repository using `.gitignore` to prevent your API key from being committed.

## Usage

Run the application:

```bash
python main.py
```

Enter a cat breed when prompted:

```text
Enter a cat breed: Maine Coon
```

The application will return information about the breed and prompt you to perform another search.
