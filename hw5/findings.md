# HW5 findings

## 1. Drawing: one search for "Monet"
(photo here)

## 2. Two questions about the code
1. In the def result, what is try and except mean? What are the difference between them and if/elif
2. In home.html, <form action="/results" method="post">, what is method="post" mean. Do we need to use it all the time when we calling our app.

## 3. Checks (4 or more, at least 2 as pytest tests)
| # | Check | Pass or fail |
|---|---|---|
| 1 | If this code are able to search base on variable other than artist? | Fail|
| 2 | When the result showm, will it shows more than one result if there are multiple? | Pass|
| 3 | Does get_artworks() return only the first 10 results, even if the API has more than 10? | Pass|
| 4 | Does the app handle an empty artist name without crashing? | Pass|

## 4. AI review
What it found that I missed: In app.py, line 20, except Exception catches all types of errors instead of only API-related errors.
What it got wrong: This way we did able to catch wrong but we can't know what type of wrogn we have and that make user confuse and also make us confuse. It should have a specific error message for each error. 

Answers to my two questions, in my own words: 

Question 1, it said " It is fall. In api.py, lines 7–8, the function uses the variable artist as the search term. Although the API's q parameter can search for other keywords,they didn't have the code for them." 

Question 3, it said "In api.py, lines 8 and 12, the code limits the search results to the first 10 artworks using "limit": 10 and [:10]. They will only return 10 artwork even if api have more than 10 artwork"

## 5. My fix
What was wrong: The code uses except Exception, which catches almost every error, including programming bugs. I want to fix it so it can catch specific error.
What I changed:
How I checked it works:
Commit before: (hash)  Commit after: (hash)

## 6. Can we ship it? (100–150 words)
Yes or no, and why:

One thing my HW4 does better:
One thing the AI's app does better:

AI use goes in `ai_use.md` (the five points on the AI Use Card).
