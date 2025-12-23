# GitHub User Analyzer

A command-line tool that fetches GitHub user information and repositories using the GitHub API, with intelligent caching to avoid rate limits.

## Features

- ✅ Fetch GitHub user profile information
- ✅ Get user's top 5 repositories sorted by stars
- ✅ SQLite caching with 5-minute TTL (Time To Live)
- ✅ Automatic retry on connection errors (exponential backoff)
- ✅ Rate limit handling (HTTP 403)
- ✅ Menu-driven interface
- ✅ Comprehensive test suite with mocking (10 tests)

## Project Structure
```
github-user-analyzer/
├── cache.py           # SQLite caching layer
├── decorators.py      # @retry and @rate_limit_handler decorators
├── client.py          # GitHub API client functions
├── main.py            # Menu-driven CLI interface
├── test_client.py     # Test suite with mocking
├── requirements.txt   # Python dependencies
├── README.md          # This file
└── .gitignore         # Git ignore rules
```

## Installation

1. **Clone the repository:**
```bash
git clone https://github.com/jandaghi14/github-user-analyzer.git
cd github-user-analyzer
```

2. **Create virtual environment:**
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## Usage

**Run the application:**
```bash
python main.py
```

**Menu Options:**
1. **Search user** - Enter a GitHub username to view profile info
2. **View user's top repos** - See top 5 repositories sorted by stars
3. **Clear cache** - Remove all cached data
4. **Exit** - Quit the application

## Example
```
=============================
====Github User Analyzer=====
=============================
1. Search user
2. View user top repos
3. Clear cache
4. Exit
=============================
Enter your choice: 1
Please enter the username: jandaghi14

Username: jandaghi14
Name: Loolo
Public Repos: 14
Followers: 2
Following: 5
```

## How It Works

### Caching System
- Stores API responses in SQLite database
- Cache expires after 5 minutes
- Reduces API calls and avoids rate limits

### Retry Logic
- Automatically retries on `ConnectionError`
- 3 attempts with exponential backoff (1s, 2s, 4s)
- Returns error message after max attempts

### Rate Limit Handling
- Detects HTTP 403 (rate limited)
- Returns `None` gracefully
- User can clear cache and try later

## Testing

**Run all tests:**
```bash
pytest test_client.py -v
```

**Test Coverage:**
- ✅ Successful user fetch
- ✅ User not found (404)
- ✅ Cache hit (no API call)
- ✅ Successful repos fetch (top 5 sorted)
- ✅ Empty repos list
- ✅ Repos from cache
- ✅ Retry on connection error
- ✅ Max retry attempts exceeded
- ✅ Rate limit handling (403)
- ✅ Repos sorted correctly by stars

## Technologies Used

- **Python 3.x**
- **requests** - HTTP library for API calls
- **sqlite3** - Built-in database for caching
- **pytest** - Testing framework
- **unittest.mock** - Mocking for isolated tests

## API Reference

### GitHub API Endpoints Used
- `GET https://api.github.com/users/{username}` - User profile
- `GET https://api.github.com/users/{username}/repos` - User repositories

**No authentication required** for basic public data access.

## Key Learnings (Day 59)

This project reinforced:
- ✅ Mocking external dependencies in tests
- ✅ `side_effect` for simulating multiple call scenarios
- ✅ Testing retry logic and error handling
- ✅ Cache expiration patterns
- ✅ Decorator patterns for cross-cutting concerns
- ✅ Testing behavior vs testing output

## Future Improvements

- [ ] Add support for pagination (more than 5 repos)
- [ ] OAuth authentication for higher rate limits
- [ ] Export results to JSON/CSV
- [ ] Add search filters (language, stars range)
- [ ] Web interface with Flask
- [ ] Visualize repo statistics

## License

This project is for educational purposes (Day 59 of Python learning journey).

## Author

**jandaghi14**  
GitHub: https://github.com/jandaghi14

---

**Day 59/60 - Consolidation Phase Complete!** 🎯  
Focus: Mocking & Testing Practice