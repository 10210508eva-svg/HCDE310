# HW5 findings

## 1. Drawing: one search for "Monet"
![Search for Monet](search-for-monet.png)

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

Question 1, try means: Python will attempt to run the code inside this block. xcept means: If an error occurs while running the try block, Python will jump to the except block instead of crashing. It is different to else and if becuase they are not asking quesiton they are more for handling error and finding error. 

Question 2, method="post": Tells the browser how to send the data using an HTTP request. It said that we don't always need to use post and get for method part. Get will be easier becuase tou are getting infromtion instead of motifying anything. Get is usually use in searching and filtering, post usually use in submitting and changing data.

## 5. My fix
What was wrong: The code uses except Exception, which catches almost every error, including programming bugs. I want t change it to other type of except so it will show the code's error if our code have some problem.
What I changed: In app.py line 20-25, I change  except function to make it not to catch alll the error.
How I checked it works: I change the url to an invalid url in api.py and test it on our app. It will shows that "Unable to connect to the API. Please try again." in home page.
Commit before: 0dd7122  Commit after: 26daf93

## 6. Can we ship it? (100–150 words)
Yes or no, and why: I don't think we should ship it. This AI-generated code only does some really basic things and still kind of isn't able to handle some errors or give clear results. It is also not ready to handle some missing information. I think we might need to add more things before we actually submit it. We do have some really basic information ready, so if that is all this website needs, then it is okay to send it out too. I personally think we should add some more features or make our code clearer before we ship it. I also think we should have some design in HTML. It looks super empty and doesn't look very user friendly right now. Maybe having some design before we ship it would also be good.

One thing my HW4 does better: My hw4 can handle all type of error and this is not able to do it.
One thing the AI's app does better: I think it do better in that it's code is easier and quicker to read because it is short.

AI use goes in `ai_use.md` (the five points on the AI Use Card).
