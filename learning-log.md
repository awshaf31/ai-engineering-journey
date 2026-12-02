# Learning Log

AI Engineering Journey — Awshaf Ahmath. One entry per study day. `(with help)` marks an answer where Claude gave the idea or the wording.

## Index

| Date | Lesson | Topic |
|---|---|---|
| 2026-10-14 | Lesson 01 | Setup, first program, study hours calculator |
| 2026-10-21 | Lesson 02 | `return` vs `print`, scope |
| 2026-10-23 | Lesson 02 | `shopping_total.py`, `sum_to(3)` trace |
| 2026-10-24 | Lesson 02 | Functions, loops, knowledge check, Week 0 summary |
| 2026-11-02 | Lesson 03 | Task 0: `plates.py` |
| 2026-11-03 | Lesson 03 | Tasks 1 and 2: exceptions, safe functions |
| 2026-11-04 | Lesson 03 | Task 3: lists |
| 2026-11-05 | Lesson 03 | Task 4: dictionaries |
| 2026-11-07 | Lesson 03 | Task 5: pytest |
| 2026-11-08 | Lesson 03 | Task 5c: break a test on purpose |
| 2026-11-09 | Lesson 03 | Independent challenge, knowledge check |
| 2026-11-11 | Lesson 03 | Report |

---

## 2026-10-14 — Lesson 01

### What I did
- I understand the terminal commands.
- Installed Homebrew and tools.
- I connected my GitHub account and created a public repository.
- Set up the project folder and virtual environment.
- Created the `.gitignore` file.
- Wrote my first Python program.
- Understand how to call a function, `print`, `input`, docstring, and run `main()`.
- Made my first commit for this lesson.
- Added a second function.
- Created a README file.

### Reflection
- **What was difficult:** Syntax errors, and writing the second function myself after the first function.
- **How I fixed it:** Reading the error, understanding it and fixing it. I tried again and again and rewrote the second function.
- **What I learned:** `print`, `input`, functions, `return`, f-strings.

### Study hours calculator (`study_hours.py`)
- **What it does:** Asks the user for hours on 5 days, then calculates the total and average.
- **How I tested it:** I entered 1, 2, 3, 4, 5. The output was `Total: 15.0` and `Average: 3.0`.
- **What was difficult:** `total` was not updated inside `main()`, and Python showed a `ValueError`.
- **How I fixed it:** I moved `total = 0` inside `main()`.
- **Bonus error:** When I typed "eight", Python showed `ValueError: could not convert string to float: 'eight'`.
- **What I learned:** A variable created inside a function exists only inside that function. I also learned `float()` and `for` loops.

---

## 2026-10-21 — Lesson 02

### `lesson02/predict.py`
- **My guess:** both are the same result: `8` and `8`.

1. **Which lines printed what? Was your guess right?** Wrong.
   - Output: `8`, then `None` (I missed this one), then `8`.
2. **Why does `print(a)` show `None`?**
   - `double_print()` shows `8` on screen because of the `print()` inside it. It has no `return`, so it gives back `None`. That is why `print(a)` shows `None`.
3. **Why can you do `b + 1` but not `a + 1`?**
   - `b` holds the number 8, so I can use it in a calculation. `a` holds `None`, and I can't add `1` to `None`.
   - `TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'`

### `lesson02/scope_bug.py`
1. **Predict: what prints, which line fails, what is the error name?**
   - It prints `110.0`.
   - I did not know the error name.
2. **Run it. Was your prediction right?**
   - `110.0` was right.
   - The failing line is `print(tax)`.
   - `NameError: name 'tax' is not defined` (I did not know the error name).
3. **Fix:** I added `result = add_tax(100.0)` and `print(result)`, and removed `print(tax)`.
4. **Two sentences:**
   - This error happened because `tax` is made inside the function, and I tried to use it outside the function.
   - I fixed it by using `return` and saving the value in `result`.

---

## 2026-10-23 — Lesson 02

### `lesson02/shopping_total.py`
- **What happens if you type `abc` for a price?** `ValueError: could not convert string to float: 'abc'`

### `sum_to(3)` trace
`sum_to` is in `lesson02/loops_practice.py`. I traced it with `n = 3`.

| Moment | `i` | `total` |
|---|---|---|
| Before the loop | none | 0 |
| 1st pass | 1 | 1 |
| 2nd pass | 2 | 3 |
| 3rd pass | 3 | 6 |

- `total` starts at 0.
- `range(1, 3 + 1)` gives 1, 2, 3.
- In the 1st pass, `i` is 1 and `total` becomes 1.
- In the 2nd pass, `i` is 2 and `total` becomes 3.
- In the 3rd pass, `i` is 3 and `total` becomes 6.
- At the end, `return` gives back `total = 6`.
- I tested a wrong version. It used `+ 1`, so it counted the passes. I fixed it with `+ i`.
- I predicted `sum_to(4) = 10` before running. I was right.

---

## 2026-10-24 — Lesson 02

### Task 2: `functions_practice.py`
- **Hardest function:** `discount_price`, because I had to find the logic and then convert it to code.
- `%` gives the remainder. `7 % 2` is 1 and `8 % 2` is 0, so a number is even when the remainder is 0.
- When an `assert` failed, Python showed `AssertionError`. I fixed the function, not the check.

### Task 4: `loops_practice.py`
- `i == 0 % 2` was wrong because `0 % 2` is 0, so the `if` asked `i == 0`. `i` starts at 1, so it never passed, `count` stayed 0, and `assert count_even(10) == 5` failed.
- `count = count + i` was wrong because it added the number itself, but I wanted to add 1.
- The line `count_even(10) == 5` without `assert` did nothing, because Python worked out the result and then threw it away.

### Knowledge check
1. `print()` is the wrong choice inside `total_cost` because it hands back `None`. In `main()`, the line `grand_total + total_cost(price, quantity)` then raises `TypeError`, because it tries to add a number and `None`.
2. A function with no `return` gives back `None`.
3. `print(tax)` fails outside `add_tax` because `tax` exists only inside `add_tax`. I get the value out with `return`.
4. In `def total_cost(price, quantity)`, `price` and `quantity` are parameters. In `total_cost(2.5, 4)`, `2.5` and `4` are arguments.
5. `range(1, 6)` gives 1, 2, 3, 4, 5. It stops before the last number, so `sum_to` needs `n + 1` because it must include `n`.
6. When an `assert` is true, nothing happens and the program keeps going. When it is false, Python raises `AssertionError`.

### Week 0 summary

**The hardest part.** The `sum_to(3)` table. At first I wrote `0, 1, 2` in the `total` column, but the correct line is `total = total + i`, which keeps the old `total` and adds the current `i`.

**Two-minute explanation.** This week I learned that a function can give a value back with `return`. `print()` only shows text on the screen, so a function with `print()` and no `return` gives back `None`. A variable like `tax` exists only inside `add_tax`, so I use `return` and save the value in `result`. In `sum_to`, a loop adds `i` to `total` on each pass and returns `total` at the end. In `count_even`, I use `i % 2 == 0` to find even numbers and add `1` to `count` each time. I built `shopping_total.py`, which asks for 3 items and prints the grand total.

---

## 2026-11-02 — Lesson 03, Task 0: `cs50p/ps2/plates.py`

1. **In `is_valid`, what does `if not (2 <= len(s) <= 6)` check? Why does it `return False`?**
   - `is_valid` checks the length of the plate (input).
   - If the length is shorter than 2 or greater than 6, it returns `False`.
   - The first rule fails, so the function returns `False` and stops.
2. **Why does the code `return False` when the first digit is `'0'`?**
   - A plate is not allowed if it breaks this rule: the first number used cannot be a `0`.
3. **What does the inner loop `for j in range(i, len(s))` check? Why is there a `break`?**
   - Once a number starts, no letter can appear afterward. If a letter appears, it returns `False`.
   - `break` stops the outer loop, so the code does not keep going to the next digits, like the `0` in `CS50`, and wrongly return `False`. (with help)
4. **`main()` called directly vs `if __name__ == "__main__":`. What could go wrong on import?**
   - The test file does `from plates import is_valid`. This runs `plates.py` top to bottom. Without the `if __name__ == "__main__"` line, `main()` would also run and the program would print or wait for input during the test.

**AI used:** yes. I used AI for hints on `nutrition.py`, and the loops in `plates.py` came from AI (told Claude on 2 Nov).

---

## 2026-11-03 — Lesson 03, Tasks 1 and 2

### `lesson03/predict_errors.py`

**My guess**
1. **Which lines print, and in which order?**
   - `print(a)` prints `42`.
   - `to_number` returns `-1`, and `print(b)` shows it.
2. **Which line stops the program? What is the error name?**
   - `print(10 / 0)` raises `ZeroDivisionError`, so the program stops.
3. **Does `done` print? Why or why not?**
   - No. An error happens before it, so the program stops.

**After running**
1. **Was my guess right?** No. The real output order:
   - `not a number`
   - `42`
   - `-1`
   - `ZeroDivisionError`
2. **Why does `not a number` print before `42`?**
   - The calls happen when I assign `a` and `b`. The `except` block printed `not a number` then. After that, `print(a)` showed `42`. (with help)
3. **Why does `done` never print?**
   - `print(10 / 0)` raises an error before `print("done")`, so the program stops.

### `lesson03/safe_functions.py`
1. **Why does `safe_int("3.5")` return `None`? Which exception happens inside the function?**
   - `int()` on text accepts only whole-number text, so `"3.5"` raises `ValueError`. (with help)
2. **What would happen to `first_item([])` without `try` and `except`? What is the error name?**
   - `[]` has no index 0, so `items[0]` raises `IndexError` and the program stops with a traceback. (with help)

**AI used:** no

---

## 2026-11-04 — Lesson 03, Task 3: `lesson03/list_practice.py`

1. **What do `7 % 2` and `8 % 2` give?**
   - `7 % 2 = 1`
   - `8 % 2 = 0`
   - If the remainder after dividing by 2 is 0, the number is even.
2. **What does `list.append` return, and why did `result = result.append(n)` break?**
   - `append` returns `None`, and the line `result = result.append(n)` then stores that `None` in `result`. On the next loop turn, `result` is `None`, and `None` has no `.append`, so Python raises `AttributeError`. (with help)
3. **Why is `1` right in `count_above` (`counter += 1`), but `n` was right in `sum_list` (`total += n`)?**
   - In `count_above`, `counter += 1` adds 1 because I am counting. In `sum_list`, `total += n` adds `n` because I am adding up all the numbers.

**AI used:** no

---

## 2026-11-05 — Lesson 03, Task 4: `lesson03/dict_practice.py`

1. **What can a dictionary do that a list cannot?**
   - It stores data as key and value pairs, so I can look up a value by its key, without a loop.
2. **What is the difference between checking a price and checking a key?**
   - Checking a key asks whether the item exists in the dictionary. Checking a price asks whether the price is zero (or empty), and it does not tell me if the item exists. (with help)
3. **`get_price` has no loop because...**
   - A dictionary can find a value directly from its key, so I do not need to check every item. (with help)

**AI used:** no (hints from Claude)

---

## 2026-11-07 — Lesson 03, Task 5: pytest

Files: `lesson03/test_practice.py` and `cs50p/ps2/test_plates.py`

1. For an invalid input, the assert must check that the function returns `False`. (with help)
2. A green result only counts if every test has an `assert` or `pytest.raises`, and pytest does not warn about duplicate test names. (with help)

**AI used:** no

---

## 2026-11-08 — Lesson 03, Task 5c: break a test on purpose

File: `lesson03/test_practice.py`

- pytest showed me that the test `test_safe_int_valid_positive` failed, because the real value was 42 and I expected 43.
- I fixed it by changing the expected value to 42 in the test, because the function was correct and my test was wrong.
- pytest shows the real value and the expected value, so I can see which side is wrong. (with help)

**AI used:** no

---

## 2026-11-09 — Lesson 03, independent challenge and knowledge check

### `lesson03/average_scores.py` and `lesson03/test_average_scores.py`
1. **Which failure in `parse_score` needs `try`/`except`, and which needs `if`?**
   - Text that is not a number, like `abc`, needs `try`/`except`, because `float("abc")` gives `ValueError`.
   - A number outside 0 to 100, like `150`, needs `if`, because `float("150")` returns `150.0` with no error, so there is no error to catch. I must check the range myself.
2. **What error does `average([])` give?**
   - `ValueError`, because my code raises it on purpose when the list is empty.

**AI used:** no

### Knowledge check
1. **What is an exception? Give two error names you have seen, and say what causes each one.**
   - An exception is a problem that arises while the program runs. Something went wrong in the code.
   - `ValueError`: the type is right, but the value is wrong. Example: `int("abc")`.
   - `ZeroDivisionError`: divide by zero. Example: `result = 10 / 0`.
2. **What does `try` / `except ValueError` do? Why is a bare `except:` a bad idea?**
   - `try` runs the code. If no error occurs, the program continues. If a `ValueError` happens, the `except ValueError` block runs its code instead. It catches only that specific error, so other unexpected errors will still stop the program. (with help)
   - A bare `except:` hides every error, even typing mistakes.
3. **What does `safe_int("abc")` give back? Why does the program not crash?**
   - It returns `None`. The program does not crash because the `except ValueError` block catches and handles the error before it can terminate the program.
4. **What is the difference between a list and a dictionary?**
   - A dictionary stores data as key and value pairs, whereas a list stores multiple items together in a single variable.
   - List example: `numbers = [3, 8, 5]`
   - Dictionary example: `prices = {"apple": 2.5, "pear": 3.0}`
5. **What does `if __name__ == "__main__":` do? Why does a test file need it?**
   - `__name__` is `"__main__"` only when I run the file directly. When another file imports it, the code under the `if` does not run.
   - The test file does `from plates import is_valid`. Without the guard, Python would read and run `plates.py` top to bottom, meaning `main()` would also run, and the program would wait for input during the test. (with help)
6. **What is the difference between an `assert` line in `main()` and a pytest test? What does `pytest.raises(ValueError)` check?**
   - In `main()`, an `assert` stops the file at the first failure, so I only see one error at a time. With pytest, I see a full report of all passing and failing tests together.
   - In my test `test_largest_empty_list_raises`, `pytest.raises(ValueError)` checks that `largest([])` raises a `ValueError`. If it does not raise, the test fails.

**AI used:** no AI, hints from Claude

---

## 2026-11-11 — Lesson 03, report

### 1. What `plates.py` does
This program checks if a license plate is valid, and prints `Valid` or `Invalid`.
- It makes sure the plate has between 2 and 6 characters.
- It must start with at least two letters.
- It may contain only letters and numbers (no punctuation or spaces).
- If there are numbers, they must go at the very end.
- The first number cannot be a zero.

### 2. `evens([1, 2, 3, 4])` line by line
- `result = []`: start with an empty list.
- `for n in [1, 2, 3, 4]`: look at each number one by one.
- `if n % 2 == 0`: check if the number is even.
- `result.append(n)`: add 2 and 4 to the list, because their check is true.
- For 1 and 3 the check is false, so nothing is added.
- `return result`: give back the final list `[2, 4]` after the loop finishes.

### 3. Hardest part: `get_price`
I used a `for` loop that replaced the `item` I was looking for with each key in the dictionary. So the function returned the wrong price, and the `kiwi` check did not give `None`. I tried many versions. It worked after I saw an example: check `if item not in prices` first, then `return prices[item]`, with no loop. (with help)

### 4. What I built in Lesson 03
- I used `try`/`except` in `safe_int`, `safe_divide` and `first_item` to handle errors without crashing.
- I wrote list functions (`sum_list`, `evens`, `count_above`, `largest`) and raised `ValueError` for an empty list.
- I wrote dictionary functions (`get_price`, `cart_total`, `cheapest`).
- I wrote 21 pytest tests, including `pytest.raises`, and I broke one test on purpose to read the report.
- I wrote `average_scores.py`, which asks for 3 valid scores and prints the average.
- I added an `if __name__ == "__main__":` guard to `plates.py`, so tests can import it.
- I updated the README with how to run the tests. (with help)

### 5. AI use
No AI. Hints from Claude, plus a worked example for `get_price` and for the shape of `main` in `average_scores.py`.

## 2026-11-11 — Problem Set 3: `cs50p/ps3/fuel.py`
- check50: 15/15 passed
- Hardest part: The hardest part of fuel.py was comparing percentages as text. My first version checked things like `"100%" < "99%"`, so it gave the wrong output because strings compare alphabetically. I fixed it by changing the calculation to a number and comparing integers instead. (with help: Claude listed the bugs, and I fixed them)
- AI used: no, hints from Claude.

## 2026-11-13 — Problem Set 3: `cs50p/ps3/taqueria.py`
- check50: 7/7 passed
- Hardest part: My first version printed the total only once, after `Ctrl-D`, but the problem wants the running total after each item. I also wrote `total = total(price_list)`, which crashed because the variable had the same name as the function. I fixed it by keeping one running `total` and printing it inside the loop. (with help: Claude listed the bugs, and I fixed them)
- AI used: no, hints from Claude

## 2026-11-15 — Problem Set 3: `cs50p/ps3/grocery.py`
- check50: 6/6 passed
- Hardest part: I renamed the loop variable from `item` to `name`, but I forgot to change the `print` line. So the program printed the same item twice. I fixed it by using `name` in both places, and now I check every use of a name after I rename it. (with help: Claude pointed out the unchanged print line)
- `.get(item, 0) + 1`: if `item` is already a key, `.get(item, 0)` returns its current count. If it is not a key yet, it returns 0, so the line adds 1 to 0 and the new item starts at 1.
- Learned from the Python docs.
- AI used: no, hints from Claude

## 2026-11-17 — Problem Set 3: `cs50p/ps3/outdated.py`
- check50: 11/11 passed
- Hardest part: The format `September 8, 1636` kept asking again, because I wrote `month_number` but never called it. Also, `split(" ")` leaves the comma on the day (`"8,"`), so `int("8,")` fails. The month-name branch needed its own steps: look up the month with `month_number`, check the comma, and remove it before `int(...)`. (with help)
- AI used: yes. Claude gave the month-name branch and the table; I typed it and tested it.

## 2026-11-20 — `cs50p/ps2/plates.py`
- Problem: the plate "AAA22A" must be invalid, because a letter comes after the numbers. My code did not reject it.
- Cause: the inner loop did not check every character after the first digit.
- Fix: I changed the inner loop to `range(i, len(s))`. Here `i` is the index of the first digit. So the loop checks from the first digit to the end of the plate. If any character in that part is not a digit, the plate is invalid.
- Test (run 20 Nov): "AAA22A" → Invalid. "AAA222" → Valid.
- What I learned: numbers are only allowed at the end, so I must test edge cases and not only normal plates.
- AI used: yes. Claude helped with the wording of this entry. The idea for `range(i, len(s))` was mine.

## 2026-11-21 — Lesson 04 Task 0

### The `for j` loop in plates.py
- I rewrote the loop on 20 Nov. I retyped my own first version and changed the range to `range(i, len(s))`.
- I tested "AAA22A" → Invalid and "AAA222" → Valid.

### Hard thing in Problem Set 3: outdated
- The problem was: the program ran, but the output was wrong.
- I saw: `1636-9-8` instead of `1636-09-08`.
- The cause was: I wrote `{month}` and `{day}`, so the numbers had no leading zero.
- I fixed it by: using `{month:02}` and `{day:02}` in the f-string.

### PS3 in five sentences
1. `fuel` reads a fraction like 3/4 and prints a percent, or E for empty and F for full.
2. `taqueria` uses a menu dictionary and prints the running total as the user adds items.
3. `grocery` counts each item in a dictionary and prints the counts in alphabetical order.
4. `outdated` reads a date in two formats and prints it as YYYY-MM-DD.
5. I learned that an f-string can add leading zeros, for example `{month:02}`.

- AI used: yes. Claude helped me write this entry on 21 Nov. (For `outdated`, Claude also gave the month-name branch, as I logged on 17 Nov.)

## 2026-11-21 — Lesson 04 Task 1
1. I ran `git switch -c more-plates-tests`. It created new branch and move to that branch.
2. I added 5 tests in `cs50p/ps2/test_plates.py` and made a commit. This commit is on the branch `more-plates-tests`.
3. On `main` I saw 7 tests. On the branch I saw 12 tests. The 5 new tests were not on `main` because commit lives on the `more-plates-tests` branch.
4. `git merge more-plates-tests` brings the branch work into the branch we are on.
5. I got a merge commit because `main` had a new commit `Add Lesson 04 task 1 notes` and the branch had a new commit `Add plates cases from check50`. Both lines moved, so Git made a merge commit. Git would do a fast-forward only if `main` had no new commits since the branch started.

## 2026-11-21 — Lesson 04 Task 3 
- `lesson04/greet_args.py`
- With the quotes, Python sees one argument, so it prints Hello, Awshaf Ahmath.
- echo $? shows 1, the exit code for an error.
- AI used: no.

### Knowledge check
1. What is the difference between a module, a library and a package? Give one example of each from this lesson.
   - Module is single python file we can `import`.
      - Eg: `import random` , `import statistics`
   - Library is a group of modules for one job
      - Eg: `random`
   - Package is library you install from the internet with `pip`.
      - Eg: `requests`, `cowsay`, `pytest`
2. What is `sys.argv[0]`? What happens if you read `sys.argv[1]` when the user typed nothing? What does `sys.exit("message")` do?
   - `sys.argv[0]`: this is the file name.
   - `sys.argv[1]` when the user typed nothing python raises `IndexError`.
   - `sys.exit("message")`: stop the program and print message as an error.
3. What does `requests.get(url, timeout=10)` do? Why must you set a timeout?
   - It sends a GET request to the URL and stops waiting after 10 seconds.
   - Without it, the program can freeze and wait forever if the server never replies.
4. What do the status codes `200` and `404` mean? What does `raise_for_status()` do? Why catch `requests.RequestException` and not only `HTTPError`?
   - 200 means the request succeeded and 404 means page or user not found.
   - `raise_for_status()` turns `4xx` or `5xx` status codes into an error that `except` can catch.
   - `HTTPError` only catches bad status codes, while `RequestException` also catches no internet, bad networks, and timeouts.
5. Why did you split `fetch_user` and `parse_user`? Why do the tests not call the network?
   - `fetch_user` gets data from the internet(or None), while `parse_user` just reads a dictionary so we can test it with fake data.
   - Tests skip the network so they work with Wi-Fi off and don't break from Github down or rate limits.
6. In Git, what is a branch? When does a merge make a merge commit, and when does Git do a fast-forward? What does `git log --oneline --graph` show?
   - A branch is separate line of work where we can make changes without touching `main`.
   - Git makes a merge commit when both `main` and the branch have new commits, and does a fast-forward when `main` has no new commits.
   - `git log --oneline --graph` shows the commit history as a tree.`*` is a commit and the lines show branches splitting and merging.

## 2026-11-25 — PS5 twttr and bank
- What I did: refactored `twttr.py` into `shorten` and `bank.py` into `value`, then wrote `test_twttr.py` (6 tests) and `test_bank.py` (5 tests). check50 is green for both.
- Bug I fixed: `shorten` returned too early, inside the loop. I fixed it by building a new string and returning it after the loop. Then I removed `.lower()` from the return line, because it changed the capital letters that should stay.
- What check50 taught me: my tests had no punctuation check, so a buggy version that removes punctuation passed. I added a test for it.
- `bank`: the rule is "starts with", not exact words. I used `.startswith()` and I check `hello` before `h` because every string starting with "hello" also starts with "h", so checking "h" first would return `20` instead of `0`.
- Mistake in my tests: two tests had the same name, so pytest ran only one.
- - AI used: yes. Hints on the `shorten` bug, naming and docstring, test ideas, and the `startswith` idea with a code skeleton with blanks for `value`. I typed all the code. Claude wrote the final wording of the "Bug I fixed" and "What check50 taught me" lines, and I checked they are true.

## 2026-11-28 — Lesson 05
- Task 1 (Part A): my prediction (number of lines) / what the real number was / why
  - Prediction: 3 lines (with help).
  - Real number: 3 lines (cat names.txt showed Ana, Ben, Cara).
  - Why: `"w"` erases the file when it opens, so the second run does not make 4 lines. The file is empty again and gets `Ana` and `Ben` again. `"a"` keeps the old data and adds `Cara` at the end. (with help)
  - AI used: yes. I asked Claude for the Part A answer and the log wording. I made the table myself.

## 2026-11-29 — Lesson 05
- Task 1 (Part B):
  - Bug: `read_names` returned `None` because `if not names` ran when the list was empty, before the loop.
  - `rstrip()` / `strip()`: it returns a new string, so I must assign it back to a variable.
  - The script run twice: `names.txt` stays at 3 lines because `"w"` overwrites the existing file.
  - AI used: yes. Claude gave the Part A answer, the log wording, and a fruits example for `read_names`. I typed the code myself.

## 2026-11-30 — Lesson 05
- Task 2:
  - `load_rows` returns a list: `list(csv.DictReader(file))` is inside the `with` block. The reader reads from the file, and the file closes when `with` ends. If I returned the reader, it would fail with "I/O operation on closed file". The list holds all the rows, so it is safe after the file is closed. (with help)
  - Row 5 (`5,Kamala,notebook,,150.00`): `int("")` raises `ValueError`, so Python jumps to the `except (ValueError, KeyError, TypeError):` block, and the row goes to `bad`. The bad row is unchanged: it keeps its original strings (`''` for the quantity), so I can save it later.
  - Row 1 (`1,Nimal,notebook,2,150.00`): `int("2")` and `float("150.00")` work, so the row goes to `good` as a new dictionary. The other keys (`order_id`, `customer`, `item`) stay the same. `quantity` becomes an `int` (2) and `price` becomes a `float` (150.0).
  - I used `{**row, ...}` for the good row because it keeps all keys and only replaces two values. A row with a missing `order_id` is not sent to `bad` by mistake. (with help)
  - `summarise`: revenue 7184.5 and `by_customer` `{'Nimal': 3627.5, 'Kamala': 357.0, 'Saman': 3200.0}`. A bug I had: no `return`, so the function gave `None` and `None["revenue"]` raised `TypeError`.
  - VS Code debugger: `FileNotFoundError` because the debugger started in the repo folder, not in `lesson05`. Fix: set `"cwd": "${fileDirname}"` in `launch.json`. (with help)
  - AI used: `summarise` yes (Claude gave a sales-per-shop example and the explanation of `dict.get`). `split_rows` yes for hints (the three bugs). `load_rows`: no (I used the shape of load_scores from the lesson example)

## 2026-12-01 — Lesson 05
- Task 3:
  - `get_path` raises `ValueError` for too few and too many arguments. `main` prints the message with `sys.exit(str(error))`, so there is no traceback.
  - `key=by_customer.get` means: for each name, Python asks the dictionary for its total money, and `max` compares the totals, not the names.
  - Bug: I called `get_path(sys.argv)` but did not save the result in a variable, so `nothing.csv` was never used. I also named a variable `sum`, which hides the Python function `sum()`.
- Task 4:
  - `newline=""` is used with the `csv` module because without it we can get extra blank lines or broken text.
  - `"w"` is OK for `bad_rows.csv` because each run should replace the old file with the new bad rows.
  - Bug: I wrote `writeheader()` and not `writer.writeheader()`, so Python gave `NameError`. The method belongs to the `writer` object.
  - Bug: `len("bad")` gave 3 because it counts the letters in the word "bad", not the rows in the list `bad`. It must be `len(bad)`.
- Task 5:
  - Tests with fake lists need no file because `split_rows` and `summarise` only work with lists and dictionaries in memory.
  - `tmp_path` is a pytest fixture that gives a temporary folder. I use it so no test file is left in my project folder.
  - Bug: `assert x, y` is not a comparison. After the comma, `y` is only the failure message, so the test can pass when it should fail. Also `isinstance(...) == 4` means `True == 4`, so the test always fails.
  - `pytest.raises` is for functions that raise an error. `split_rows` does not raise: it catches the error and puts the row in `bad`.
- AI used:
  - Task 3: yes, hints from Claude on `key=`, saving `path`, and the name `sum`. I typed the code.
  - Task 4: yes, hints from Claude on `writer.writeheader()` and `len(bad)`. I typed the code.
  - Task 5: yes, hints from Claude on the asserts, `match=`, and `tmp_path`. I typed the tests.
  - Log wording: yes, Claude helped with the wording of this entry.

### Knowledge check

1. What does `with open(...) as file:` do for you? What can go wrong if you do not use `with`?
   - The `open()` function opens a file for reading or writing.
   - The `with` automatically close a file after the operation is completed.
   - Without `with`, data can stay unsaved, the file can stay open, and an error inside the block can skip closing the file.
2. What is the difference between modes `"r"`, `"w"` and `"a"`? Which one can delete your data?
   - "w" : Creates a file or overwrites content (this can delete your data)
   - "a" : Add new content without deleting existing content.
   - "r" : Read the file
3. A line read from a file ends with `\n`. Why does that matter, and how do you fix it?
   - `print()` prints `\n` as a line break, so you see an extra blank line, and a name in your list keeps `\n` at the end.
   - Remove it with `.strip()` or `.rstrip()`, as in `read_names`.
4. What type is every value that `csv.DictReader` gives you? What error do you get when `int("")` fails, and what error do you get when the value is `None`?
   - Each row is a dictionary, and every value in it is a string (str).
   - int("") gives ValueError.
   - When a value is None, trying to convert it like float(None) gives TypeError.
5. Why does `load_rows` return `list(reader)` **inside** the `with` block?
   - The file closes when the with block ends, and reader needs the open file to read. `list(reader)` reads the rows into a list before the file closes.
6. Why do `split_rows` and `summarise` not read or write files? How does that help your tests?
   - They take data in memory (like lists and dictionaries) and give back lists or summary dictionaries without using files.
   - In tests, you can pass small fake lists straight to them without making files.
7. What is `tmp_path`? Why do we use it and not a file in the project folder?
   - `tmp_path` is a pytest fixture that gives a temporary folder for tests.
   - It stops test files from staying in your project folder and stops tests from breaking when files change.

-  Hardest part:
   My hardest part was the tests. I wrote `assert x, y` and `isinstance(...) == 4`.
   The first one always passed and the second one always failed. I found it
   when I changed 4 to 5 and saw that the test result did not change. I fixed it
   with one question per assert: one for the value (`== 4`) and one for the type
   (`isinstance`). The second hard part was `read_names`: `if not names` was
   in the wrong place, so it returned `None`. I fixed it by tracing the empty list.

- AI used:
   Yes. Claude gave the Part A answer, the log wording, and worked examples for
   `read_names` (fruits) and `summarise` (sales per shop). Claude also gave hints
   on bugs in Tasks 2–5. I typed all the code myself.