# AI Use Log — HW5

## 1. Date and AI Tools Used

**Date:** November 11, 2026

**AI Tools:**
- GitHub Copilot Chat in VS Code
- ChatGPT
**Stage:** Stage 4 — Spec First

## 2. What I Asked AI to Do

I ask chatGPT to review app and api. I ask it do ai reviewing and help me on fixing part. 

## 3. What AI Generated

### ChatGPT

- Suggested possible bugs and improvements.
- Explained why `except Exception` could make debugging harder.
- Suggested changing it to `except requests.exceptions.RequestException`.
- Explained how to test the error handling by temporarily using an invalid API URL.

## 4. How I Checked and Changed the Code

I reviewed the AI-generated code and created four checks to test its functionality. I also identified an issue with the error handling in `app.py`. I changed `except Exception` to `except requests.exceptions.RequestException` and updated the error message to make it more user-friendly. To test the change, I temporarily changed the API URL to an invalid URL and searched for an artist. The app displayed "Unable to connect to the API. Please try again." I then restored the original API URL.

## 5. Reflection

I use ai to check a lot of thing this time. It is a good experience and I can understand most part of it now becuase we learn a lot of python these past weeks.

## 6. Full AI Chat Transcripts
Q1 here is the api and app I have for my flask, can you "Review this Flask app for bugs, missing error handling, accessibility and security problems. For each one, point to the line."

A1 I reviewed your `api.py` and `app.py` from the screenshots. Your Flask app has a good basic structure! You already handle empty searches, limit results to 10, and catch API errors.

However, I found several potential bugs, missing error handling, accessibility concerns, and security problems.

## 1. Review of `api.py`

| Line  | Category               | Problem                                                                                                                      | Suggested fix                                                           |
| ----- | ---------------------- | ---------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| 10–11 | Error handling         | `requests.get()` can fail because of a timeout or connection error. These errors are not handled inside `api.py`.            | Catch `requests.exceptions.RequestException`, or handle it in `app.py`. |
| 12    | Bug / Error handling   | `.get("data", [])` assumes that `data` is a list. If the API returns `null` or another unexpected format, slicing can crash. | Check that `data` is a list before returning it.                        |
| 10    | Security / Reliability | The artist input is sent directly to the API without a length limit. Very long input could cause unnecessary requests.       | Set a reasonable maximum input length.                                  |
| 8, 12 | Code quality           | Both `"limit": 10` and `[:10]` limit results to 10. This is redundant, although not a bug.                                   | Keep both for extra protection or remove the slice.                     |

## 2. Review of `app.py`

| Line | Category         | Problem                                                                                                                                                         | Suggested fix                                                                  |
| ---- | ---------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ |
| 15   | Input validation | The code removes extra spaces but does not limit the length of the artist's name.                                                                               | Check the input length before searching.                                       |
| 20   | Error handling   | `except Exception` catches every error, including programming bugs, which makes debugging harder.                                                               | Catch specific request-related exceptions.                                     |
| 21   | Security         | `f"Something broke the request: {e}"` displays internal error details to users.                                                                                 | Show a generic message and log the actual error privately.                     |
| 22   | Error handling   | There is no explicit check for an empty artwork list.                                                                                                           | Display a friendly message when no artwork is found.                           |
| 13   | Security         | The `/results` route accepts POST requests without CSRF protection. This is a low-risk issue for a read-only search, but matters if the app later changes data. | Use GET for searches, or add CSRF protection for state-changing POST requests. |
| 26   | Security         | `debug=True` enables Flask's interactive debugger, which is dangerous if exposed publicly.                                                                      | Disable debug mode in production.                                              |

## 3. Accessibility concerns

I can identify areas to check, but I would need to see your `home.html` and `results.html` to confirm these problems.

| File           | Potential issue                                          | Suggested fix                                                           |
| -------------- | -------------------------------------------------------- | ----------------------------------------------------------------------- |
| `home.html`    | The search field might not have an accessible label.     | Add a `<label>` connected to the input using `for` and `id`.            |
| `home.html`    | Error messages might not be announced to screen readers. | Use `role="alert"` for important errors.                                |
| `results.html` | Artwork images might not have alternative text.          | Add meaningful `alt` text describing each image or its purpose.         |
| `results.html` | Results might not use proper headings.                   | Use an `<h1>` for the page title and appropriate headings for artworks. |
| `results.html` | Missing artwork fields might display as blank or `None`. | Provide fallback values such as `"Unknown artist"`.                     |

## 4. What your app already does well

Line 10 (`api.py`): Uses a 10-second timeout to prevent requests from waiting indefinitely.

Line 11 (`api.py`): Checks for HTTP errors using `raise_for_status()`.

Lines 15–17 (`app.py`): Handles empty search input without crashing.

Lines 18–21 (`app.py`): Catches exceptions from the API call.

Line 12 (`api.py`): Limits returned results to a maximum of 10 when `data` is a list.

## 5. Summary for your HCDE 310 `findings.md`

You can use this as a starting point for your assignment:

## Flask App Review Findings

I reviewed my Flask app for bugs, missing error handling, accessibility, and security problems.

1. **Missing error handling (`api.py`, line 12):** The code assumes the API always returns a list of artworks. If the API returns an unexpected format, the app could crash.
2. **Input validation (`app.py`, line 15):** The app checks for empty input but does not limit how long the search term can be.
3. **Error handling (`app.py`, lines 20–21):** The app catches all exceptions and displays technical error messages directly to users. I should use more specific exception handling and provide a friendlier message.
4. **No-results feedback (`app.py`, line 22):** The app does not explicitly handle searches that return zero artworks. I should make sure users receive a clear message when no results are found.
5. **Security (`app.py`, line 26):** Debug mode is enabled. This is useful during development but should be disabled when the app is deployed.
6. **Accessibility (HTML templates):** I need to check whether my search input has an accessible label, artwork images have alternative text, and error messages are accessible to screen readers.

Overall, my app already handles empty search terms and some API errors. However, I could improve its reliability, accessibility, and security by adding better input validation, more specific error handling, and accessible HTML elements.

Important: These are findings from reviewing the code, not confirmed failures from running tests. Some are potential risks or improvements rather than existing bugs.

If you send me your `home.html` and `results.html`, I can finish the accessibility review and identify the exact HTML line numbers too.

Q2 I need what adn why, wrte a what nd why for me, I select on of the option.

A2 What: In app.py, line 20, except Exception catches all types of errors instead of only API-related errors.

Why: This can hide other bugs in the code and make it harder to figure out what went wrong. It would be better to catch specific errors so we can identify and fix problems more easily.

Q3 what is the good one to fix

A3 I recommend fixing `app.py`, lines 16–17: `except Exception` catches every error.

This is a good choice for your HCDE 310 assignment because it's easy to understand, only requires a small code change, and improves error handling.

### What and Why

What: The code uses `except Exception`, which catches almost every error, including programming bugs.

Why: This makes debugging harder because different types of errors are treated the same way. It can also show technical error messages to users instead of helpful messages.

### Original code (`app.py`, lines 16–17)

```
except Exception as e:    return render_template("home.html", message=f"Something broke the request: {e}")
```

### Suggested fix

```
except requests.exceptions.RequestException:    return render_template(        "home.html",        message="Unable to connect to the API. Please try again."    )
```

You'll also need to add `import requests` at the top of `app.py`.

### Why this fix is better

- Only catches errors related to API requests.
- Doesn't hide unrelated programming bugs.
- Shows users a clearer error message.
- Doesn't expose technical error details.

One important detail: This fix handles request-related errors, but not invalid JSON responses. You could add separate handling for those later.

I think this is one of the easiest and most meaningful improvements you can make without changing how your app works.

Q4 So we don't catch the error like type wrong or something

A4 Yes, exactly! But there are two different types of errors to think about.

### 1. User input errors (typing something wrong)

For example, if someone searches for `"Picaso"` instead of `"Picasso"`:

- The API will still receive the search.
- It might return no results or unexpected results.
- This usually doesn't cause a Python error, so `except` won't catch it.

You would handle this by checking whether the results list is empty and showing something like "No artworks found."

### 2. Programming errors (bugs in the code)

For example, if you accidentally write:

```
artworks = get_artworks(artist)print(artworks[100])
```

This could cause an `IndexError` if there aren't enough artworks.

Your original code:

```
except Exception as e:
```

Would catch that error if it happened inside the `try` block.

But the suggested fix:

```
except requests.exceptions.RequestException:
```

Would not catch that programming error. Instead, Flask would report it, making the bug easier to find and fix.

### What about API errors?

`requests.exceptions.RequestException` catches request-related problems such as connection failures, timeouts, and HTTP errors raised by `raise_for_status()`.

So the goal isn't to stop catching errors. It's to catch the errors you expect and handle them appropriately, while allowing unexpected programming bugs to be visible during development.

For your assignment, you could write:

What: The code catches all exceptions instead of only API-related errors.

Why: Catching every error can hide programming mistakes and make debugging harder. Catching specific errors helps developers identify problems while still handling expected API failures.

Q5 what happen here, I think I want to do this error fix more

A5 Looking at your screenshot, I think you're trying to fix the error handling problem (`except Exception`) instead of the artist search limitation. That's a good fix for your assignment!

Your code is almost correct, but there is one thing you need to check.

## 1. What's happening in your code?

In your screenshot, you changed:

Before:

```
except Exception as e:    return render_template("home.html", message=f"Something broke the request: {e}")
```

After:

```
except requests.exceptions.RequestException:    return render_template(        "home.html",        message="Unable to connect to the API. Please try again."    )
```

This change means your app will now catch API request errors specifically, instead of catching almost every kind of error.

However, I noticed that your screenshot starts at line 3, so I can't confirm whether you've added:

```
import requests
```

at the top of `app.py`.

If you haven't, you'll get a `NameError` when Python tries to evaluate that exception handler.

## 2. What I recommend changing

Your imports should look like this:

```
import requestsfrom flask import Flask, render_template, requestfrom api import get_artworks
```

Then keep your updated exception handler:

```
try:    artworks = get_artworks(artist)except requests.exceptions.RequestException:    return render_template(        "home.html",        message="Unable to connect to the API. Please try again."    )
```

This is enough for the basic fix.

## 3. How to test whether the fix works

You can temporarily change the API URL in `api.py` to something invalid:

```
URL = "https://invalid-api-example.com"
```

Then run your Flask app and search for an artist.

Expected result: The app should display:

> Unable to connect to the API. Please try again.

After testing, restore the original API URL.

You can also test this without changing `api.py` by using pytest and mocking a request failure.

## 4. What and Why for your assignment

**What:** The original code uses `except Exception`, which catches almost every error, including programming errors. I changed it to `except requests.exceptions.RequestException` so the app only catches API request-related errors.

**Why:** Catching every error makes it harder to identify programming bugs. By catching specific errors, the app can handle API failures without hiding other problems. I also changed the error message to make it easier for users to understand what happened.

One more thing: Your terminal shows that you successfully pushed your code to GitHub, but that doesn't mean the updated error handling has been tested yet. You should run your app and verify that the error message appears when an API request fails.

Q6 how I check if it is working
A6 You can test your fix directly in VS Code! Since you changed the error handling, we want to check whether your app shows a friendly message when the API fails.

### Step 1. Temporarily break the API URL

Open `hw5/api.py`.

Find:

```
URL = "https://api.artic.edu/api/v1/artworks/search"
```

Temporarily change it to:

```
URL = "https://invalid-api-example.com"
```

Save the file with `Command + S`.

### Step 2. Run your Flask app

In your VS Code terminal, enter:

```
cd hw5
flask --app app run --debug
```

If you're already inside the `hw5` folder, skip `cd hw5`.

Then open:

[http://127.0.0.1:5000](http://127.0.0.1:5000?utm_source=chatgpt.com)

### Step 3. Test the search

Type `Picasso` into the search box and click Search.

Because the API URL is invalid, the request should fail.

Expected result — Pass

Your page displays:

> Unable to connect to the API. Please try again.

If you see this message, your new error handler is working for that request failure.

If you instead see a Flask error page mentioning `NameError` or another exception, check your terminal for the error details.

### Step 4. Restore the original URL

Change `api.py` back to:

```
URL = "https://api.artic.edu/api/v1/artworks/search"
```

Save it, then search for `Picasso` again.

If artwork results appear, you've confirmed that normal searches still work.

### Step 5. Record your test

You can put this in `findings.md` after verifying the results:

| Check                                                                          | Pass or fail                          |
| ------------------------------------------------------------------------------ | ------------------------------------- |
| Does the app display a user-friendly error message when the API request fails? | Pass, if the expected message appears |
| Does the app still search for artworks when the API URL is correct?            | Pass, if artwork results appear       |

Important: The first test verifies that your app catches a connection-related error. It doesn't prove that every possible API or programming error is handled correctly.

Q7 Sorry can you answer this two questions 1. In the def result, what is try and except mean? What are the difference between them and if/elif
2. In home.html, <form action="/results" method="post">, what is method="post" mean. Do we need to use it all the time when we calling our app.

A7 Of course! These are actually two really important concepts in Python and Flask. I'll explain them using your own code from HCDE 310.

## 1. What do `try` and `except` mean? How are they different from `if/elif`?

### A. `try` and `except` — Handling errors

In your `app.py`, you have:

```
try:    artworks = get_artworks(artist)except Exception as e:    return render_template("home.html", message=f"Something broke the request: {e}")
```

`try` means: Python will attempt to run the code inside this block.

`except` means: If an error occurs while running the `try` block, Python will jump to the `except` block instead of crashing.

For example, imagine someone searches for "Monet."

How your `try/except` works

TRY

`get_artworks("Monet")`

Did an error occur?

No error

Continue to display the artworks

Error occurs

Run `except` and show an error message

For example, if the Art Institute of Chicago API is unavailable, `get_artworks()` might raise a connection error. Your `except` block catches it and returns the home page with an error message.

### B. `if/elif/else` — Checking conditions

These are used when you want Python to make a decision based on a condition.

```
if artist == "":    print("Please enter an artist")elif artist == "Monet":    print("Searching for Monet")else:    print("Searching for another artist")
```

Python checks the conditions and runs the first matching branch.

### What's the difference?

|                  | `try/except`                              | `if/elif/else`                                |
| ---------------- | ----------------------------------------- | --------------------------------------------- |
| Purpose          | Handle errors                             | Make decisions                                |
| When it runs     | When code succeeds or raises an exception | Based on whether conditions are true or false |
| Example          | API connection fails                      | User enters an empty search                   |
| Prevent crashes? | Can catch certain errors                  | Doesn't automatically catch exceptions        |

In your app, you actually use both!

```
if not artist:    return render_template("home.html", message="No search term entered.")try:    artworks = get_artworks(artist)except Exception as e:    return render_template("home.html", message=f"Something broke: {e}")
```

The `if` checks whether the user entered something. The `try/except` handles errors that might happen when searching the API.

One important detail: `except Exception` is very broad. Later, you can learn to catch specific errors, such as `requests.exceptions.RequestException`.

## 2. What does `method="post"` mean in HTML?

Your `home.html` has:

```
<form action="/results" method="post">
```

There are two important parts:

- `action="/results"`: Tells the browser where to send the form data.
- `method="post"`: Tells the browser how to send the data using an HTTP request.

### GET vs. POST

The two common methods for HTML forms are `GET` and `POST`.

Example: Searching for Monet

GET

Search information appears in the URL

/results?artist=Monet

POST

Search information is sent in the request body

/results

Request body: artist=Monet

| GET                                | POST                                                 |
| ---------------------------------- | ---------------------------------------------------- |
| Common for searching and filtering | Common for submitting or changing data               |
| Data appears in URL parameters     | Data is sent in request body                         |
| Easy to bookmark or share results  | Results are not automatically represented in the URL |
| Default HTML form method           | Must specify `method="post"`                         |

Note that POST is not automatically secure or encrypted. HTTPS is what protects data in transit.

### Do you always need to use POST?

No! You can use either GET or POST depending on what your app does.

For your artwork search app, GET would actually be a good choice, because you're only searching for information, not modifying anything.

Your current Flask code supports both:

```
@app.route("/results", methods=["GET", "POST"])def results():    artist = (request.values.get("artist") or "").strip()
```

`request.values` can read parameters from both GET query strings and POST form data.

So you could change your HTML to:

```
<form action="/results" method="get">
```

And your current Flask route would still work.

### Quick knowledge check

Your app searches for artworks without saving or changing any data. Which HTTP method is usually more appropriate?

POST

GET

Both are required at the same time

The two things to remember for HCDE 310: `if/elif` is for making decisions, while `try/except` is for handling errors. `GET` is generally for retrieving information, while `POST` is commonly for submitting data to be processed or changed.