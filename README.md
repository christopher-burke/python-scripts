# Python Scripts

[![CI](https://github.com/christopher-burke/python-scripts/actions/workflows/ci.yml/badge.svg)](https://github.com/christopher-burke/python-scripts/actions/workflows/ci.yml)

These are Python scripts I have created, modified, or used. Some scripts are for fun, while others have practical use in day-to-day workflows.

## Installation

Requires Python 3.10+.

```bash
# Install the package and CLI commands
pip install .

# Or install in editable mode with dev tools (pytest, ruff, mypy)
pip install -e ".[dev]"
```

Optional extras are available for specialized scripts: `readme`, `web`, `images`.

## CLI Commands

Use the unified `cb-scripts` command (`cb-scripts --help`, `cb-scripts <subcommand>`) or invoke any command directly:

| Command | Description |
| --- | --- |
| `cb-scripts <subcommand>` | Unified CLI dispatcher for all commands below (`--help`, `--version`). |
| `action_verb` | Print a random action verb. |
| `breathe` | Run a rhythmic breathing loop (`Ctrl+C` to stop). |
| `clipboardhistory` | Log clipboard changes to `~/clipboard_history.json`. |
| `greet` | Print a time-of-day greeting. |
| `hourchime <sound_file> [--at :00]` | Play a sound file every hour (macOS `afplay`). |
| `next_action` | Suggest a random next activity. |
| `programming_quote` | Fetch and print a random programming quote. |
| `randompw [length]` | Generate a cryptographically secure random password (default length: 20). |
| `cb-scripts wordle-starter` | Print a random 5-letter Wordle starter word. |
| `cb-scripts random-name [-n COUNT]` | Generate one or more random names. |
| `cb-scripts stpatty` | Print a random St. Patrick's Day blessing. |
| `cb-scripts roll-dice [-s SIDES] [-n COUNT]` | Roll one or more dice (default: 1d6). |
| `cb-scripts coin-flip [times]` | Flip a coin one or more times. |

## Development

```bash
# Optional: enable pre-commit hooks for automatic Ruff checks on commit
pre-commit install

ruff check .
ruff format --check .
mypy
pytest
python -m cb_scripts.readme --check
```

## Scripts

There are now 167 Python files in this repo.

| Script | DocString |
| --- | --- |
|<a href="./cb_scripts/__init__.py">cb\_scripts/\_\_init\_\_.py</a>|No docstring provided.|
|<a href="./cb_scripts/action_verb.py">cb\_scripts/action\_verb.py</a>|Action Verbs.|
|<a href="./cb_scripts/ad/account_expiration.py">cb\_scripts/ad/account\_expiration.py</a>|Account Expiration|
|<a href="./cb_scripts/arrange_files.py">cb\_scripts/arrange\_files.py</a>|Arrange Files - File organizer.|
|<a href="./cb_scripts/article_fetcher.py">cb\_scripts/article\_fetcher.py</a>|Get Articles from website urls.|
|<a href="./cb_scripts/baseball/__init__.py">cb\_scripts/baseball/\_\_init\_\_.py</a>|No docstring provided.|
|<a href="./cb_scripts/baseball/batter.py">cb\_scripts/baseball/batter.py</a>|No docstring provided.|
|<a href="./cb_scripts/baseball/pitcher.py">cb\_scripts/baseball/pitcher.py</a>|No docstring provided.|
|<a href="./cb_scripts/baseball/player.py">cb\_scripts/baseball/player.py</a>|No docstring provided.|
|<a href="./cb_scripts/basic_logging.py">cb\_scripts/basic\_logging.py</a>|Basic Logging template.|
|<a href="./cb_scripts/biggest_file.py">cb\_scripts/biggest\_file.py</a>|Find Biggest file.|
|<a href="./cb_scripts/binary_search.py">cb\_scripts/binary\_search.py</a>|Binary Search Algorithm implmentation.|
|<a href="./cb_scripts/bored.py">cb\_scripts/bored.py</a>|Bored - Suggest an activity with boredapi.com.|
|<a href="./cb_scripts/breathe.py">cb\_scripts/breathe.py</a>|Rhythmic breathing.|
|<a href="./cb_scripts/bst.py">cb\_scripts/bst.py</a>|Binary Search Tree.|
|<a href="./cb_scripts/case.py">cb\_scripts/case.py</a>|Switch variable case.|
|<a href="./cb_scripts/cipher/aes_cipher.py">cb\_scripts/cipher/aes\_cipher.py</a>|AES encryption using PyCrypto.|
|<a href="./cb_scripts/cipher/cipher.py">cb\_scripts/cipher/cipher.py</a>|Cipher for encryption/decryption.|
|<a href="./cb_scripts/cipher/reckon.py">cb\_scripts/cipher/reckon.py</a>|Reckon - simple substitution cipher.|
|<a href="./cb_scripts/cipher/rotational_cipher.py">cb\_scripts/cipher/rotational\_cipher.py</a>|Rotational Cipher.|
|<a href="./cb_scripts/circles.py">cb\_scripts/circles.py</a>|No docstring provided.|
|<a href="./cb_scripts/city_times/__init__.py">cb\_scripts/city\_times/\_\_init\_\_.py</a>|No docstring provided.|
|<a href="./cb_scripts/city_times/app.py">cb\_scripts/city\_times/app.py</a>|No docstring provided.|
|<a href="./cb_scripts/cli.py">cb\_scripts/cli.py</a>|CLI entry points for cb_scripts.|
|<a href="./cb_scripts/clipboard_history.py">cb\_scripts/clipboard\_history.py</a>|Clipboard History.|
|<a href="./cb_scripts/clock.py">cb\_scripts/clock.py</a>|Simple clock using tkinter.|
|<a href="./cb_scripts/clone-github.py">cb\_scripts/clone-github.py</a>|Clone GitHub Repos.|
|<a href="./cb_scripts/coffee_repo_archive.py">cb\_scripts/coffee\_repo\_archive.py</a>|Archive Coffee-Repo list in README.md.|
|<a href="./cb_scripts/coffee_repo_master.py">cb\_scripts/coffee\_repo\_master.py</a>|Create Coffee-Repo Master list.|
|<a href="./cb_scripts/coin_flip.py">cb\_scripts/coin\_flip.py</a>|Coin Flip.|
|<a href="./cb_scripts/collatz_conjecture.py">cb\_scripts/collatz\_conjecture.py</a>|Collatz Conjecture.|
|<a href="./cb_scripts/correct_mistakes.py">cb\_scripts/correct\_mistakes.py</a>|Digital Mistakes kata.|
|<a href="./cb_scripts/crawl.py">cb\_scripts/crawl.py</a>|Crawler.|
|<a href="./cb_scripts/csv_to_json.py">cb\_scripts/csv\_to\_json.py</a>|Convert CSV file to JSON file.|
|<a href="./cb_scripts/date_info.py">cb\_scripts/date\_info.py</a>|Number of days from/until start/end of the month.|
|<a href="./cb_scripts/db_template.py">cb\_scripts/db\_template.py</a>|SQLite3 database creation.|
|<a href="./cb_scripts/default_pw_generator.py">cb\_scripts/default\_pw\_generator.py</a>|Default initial password generator.|
|<a href="./cb_scripts/delta_date.py">cb\_scripts/delta\_date.py</a>|Return the delta of the current date.|
|<a href="./cb_scripts/demo/__init__.py">cb\_scripts/demo/\_\_init\_\_.py</a>|No docstring provided.|
|<a href="./cb_scripts/demo/abc_demo.py">cb\_scripts/demo/abc\_demo.py</a>|Abstract Base Class (ABC) testing.|
|<a href="./cb_scripts/demo/aiohttp_demo.py">cb\_scripts/demo/aiohttp\_demo.py</a>|Demo of aiohttp package.|
|<a href="./cb_scripts/demo/async_hello_world.py">cb\_scripts/demo/async\_hello\_world.py</a>|`Hello, world.` example using asyncio.|
|<a href="./cb_scripts/demo/asyncio_demo.py">cb\_scripts/demo/asyncio\_demo.py</a>|Demo on asyncio.|
|<a href="./cb_scripts/demo/asyncio_demo_2.py">cb\_scripts/demo/asyncio\_demo\_2.py</a>|Asyncio demo finding next prime numbers for a list.|
|<a href="./cb_scripts/demo/car.py">cb\_scripts/demo/car.py</a>|Car class.|
|<a href="./cb_scripts/demo/difflib_demo.py">cb\_scripts/demo/difflib\_demo.py</a>|Example of difflib.|
|<a href="./cb_scripts/demo/hello_asyncio.py">cb\_scripts/demo/hello\_asyncio.py</a>|Hello, World! Asyncio demo.|
|<a href="./cb_scripts/demo/itertools_demo.py">cb\_scripts/demo/itertools\_demo.py</a>|Itertools demo.|
|<a href="./cb_scripts/demo/monkey_patching.py">cb\_scripts/demo/monkey\_patching.py</a>|Monkey Patching - dynamically modify a class or module at runtime.|
|<a href="./cb_scripts/demo/multiprocessing_demo.py">cb\_scripts/demo/multiprocessing\_demo.py</a>|multiprocessing demo.|
|<a href="./cb_scripts/demo/shelve_.py">cb\_scripts/demo/shelve\_.py</a>|Shelve demo.|
|<a href="./cb_scripts/demo/singledispatch_demo.py">cb\_scripts/demo/singledispatch\_demo.py</a>|Sample of functools.singledispatch.|
|<a href="./cb_scripts/demo/turtle_demo.py">cb\_scripts/demo/turtle\_demo.py</a>|Demo of the turtule module.|
|<a href="./cb_scripts/dev_utils.py">cb\_scripts/dev\_utils.py</a>|Collection of Utilities.|
|<a href="./cb_scripts/dict_utils.py">cb\_scripts/dict\_utils.py</a>|Dictonary Utils.|
|<a href="./cb_scripts/distinct_file_finder.py">cb\_scripts/distinct\_file\_finder.py</a>|Distinct Files in directory.|
|<a href="./cb_scripts/divisors.py">cb\_scripts/divisors.py</a>|Divisors: Find all the divisors of a number.|
|<a href="./cb_scripts/dug_dice.py">cb\_scripts/dug\_dice.py</a>|Dug Dice.|
|<a href="./cb_scripts/envvars.py">cb\_scripts/envvars.py</a>|Environment Variables.|
|<a href="./cb_scripts/execution_time.py">cb\_scripts/execution\_time.py</a>|Execution Time.|
|<a href="./cb_scripts/external_ip.py">cb\_scripts/external\_ip.py</a>|External IP - using requests, get the extrenal IP Address.|
|<a href="./cb_scripts/fake_names_addresses.py">cb\_scripts/fake\_names\_addresses.py</a>|Fake Names and addresses.|
|<a href="./cb_scripts/fake_text.py">cb\_scripts/fake\_text.py</a>|Fake text generator.|
|<a href="./cb_scripts/fantasy_keepers.py">cb\_scripts/fantasy\_keepers.py</a>|Get Fantasy Baseball Keepers from years past.|
|<a href="./cb_scripts/fantasy_matchup_week.py">cb\_scripts/fantasy\_matchup\_week.py</a>|Week number matchups for Fantasy Baseball.|
|<a href="./cb_scripts/fibonacci.py">cb\_scripts/fibonacci.py</a>|Fibonacci.|
|<a href="./cb_scripts/find_all_links.py">cb\_scripts/find\_all\_links.py</a>|Find all links from url.|
|<a href="./cb_scripts/find_files.py">cb\_scripts/find\_files.py</a>|Find all files matching a pattern.|
|<a href="./cb_scripts/find_local_ips.py">cb\_scripts/find\_local\_ips.py</a>|Find all local ip addresses in an ip network.|
|<a href="./cb_scripts/five_oclock_whistle.py">cb\_scripts/five\_oclock\_whistle.py</a>|Five O'clock Whistle.|
|<a href="./cb_scripts/fizz_buzz.py">cb\_scripts/fizz\_buzz.py</a>|FizzBuzz Test.|
|<a href="./cb_scripts/flatten.py">cb\_scripts/flatten.py</a>|Flatten iterable.|
|<a href="./cb_scripts/game_on.py">cb\_scripts/game\_on.py</a>|Game on.|
|<a href="./cb_scripts/home_dir.py">cb\_scripts/home\_dir.py</a>|Home directory.|
|<a href="./cb_scripts/hour_chime.py">cb\_scripts/hour\_chime.py</a>|Play sound file at the top of every hour.|
|<a href="./cb_scripts/html_decorators.py">cb\_scripts/html\_decorators.py</a>|HTML Decorators Example.|
|<a href="./cb_scripts/html_download.py">cb\_scripts/html\_download.py</a>|Download HTML page using standard library.|
|<a href="./cb_scripts/http_server.py">cb\_scripts/http\_server.py</a>|Python Http server ("Hello, World!").|
|<a href="./cb_scripts/iTunes.py">cb\_scripts/iTunes.py</a>|Python Script to get the Track, Artist and Album from iTunes.|
|<a href="./cb_scripts/ifttt/__init__.py">cb\_scripts/ifttt/\_\_init\_\_.py</a>|No docstring provided.|
|<a href="./cb_scripts/ifttt/ifttt_event_trigger.py">cb\_scripts/ifttt/ifttt\_event\_trigger.py</a>|IFTTT Maker Webhooks event trigger.|
|<a href="./cb_scripts/images/convert.py">cb\_scripts/images/convert.py</a>|Convert an image using Pillow.|
|<a href="./cb_scripts/indenter.py">cb\_scripts/indenter.py</a>|Indentor using context manager.|
|<a href="./cb_scripts/inquisitor.py">cb\_scripts/inquisitor.py</a>|List file type info.|
|<a href="./cb_scripts/internet_test.py">cb\_scripts/internet\_test.py</a>|Internet working.|
|<a href="./cb_scripts/isogram.py">cb\_scripts/isogram.py</a>|Isogram - determine if a word is an isogram.|
|<a href="./cb_scripts/isomorphic.py">cb\_scripts/isomorphic.py</a>|Isomorphic strings.|
|<a href="./cb_scripts/itertools_recipes.py">cb\_scripts/itertools\_recipes.py</a>|Itertools Recipes.|
|<a href="./cb_scripts/latest_python_FTP_version.py">cb\_scripts/latest\_python\_FTP\_version.py</a>|Get the latest stable version number of Python from FTP site.|
|<a href="./cb_scripts/latest_python_download.py">cb\_scripts/latest\_python\_download.py</a>|Download latest Python from FTP site.|
|<a href="./cb_scripts/latest_python_version.py">cb\_scripts/latest\_python\_version.py</a>|Get the latest version number of Python.|
|<a href="./cb_scripts/leap_year.py">cb\_scripts/leap\_year.py</a>|Leap Year tester.|
|<a href="./cb_scripts/list_modules.py">cb\_scripts/list\_modules.py</a>|List modules used in Python files.|
|<a href="./cb_scripts/list_virtualenvs.py">cb\_scripts/list\_virtualenvs.py</a>|List all virtualenvs.|
|<a href="./cb_scripts/location.py">cb\_scripts/location.py</a>|Location data based on External IP address.|
|<a href="./cb_scripts/lock_screen.py">cb\_scripts/lock\_screen.py</a>|Lock the Screen.|
|<a href="./cb_scripts/logging_example.py">cb\_scripts/logging\_example.py</a>|logging example.|
|<a href="./cb_scripts/lyrics.py">cb\_scripts/lyrics.py</a>|How does it go? - Lyrics scraper.|
|<a href="./cb_scripts/make_gif.py">cb\_scripts/make\_gif.py</a>|Create gif from directory.|
|<a href="./cb_scripts/md_list_maker.py">cb\_scripts/md\_list\_maker.py</a>|Markdown list maker.|
|<a href="./cb_scripts/meaning.py">cb\_scripts/meaning.py</a>|Look up the meaning of a word.|
|<a href="./cb_scripts/monty_hall.py">cb\_scripts/monty\_hall.py</a>|Monty Hall Game.|
|<a href="./cb_scripts/mouse_mover.py">cb\_scripts/mouse\_mover.py</a>|Mouse Mover.|
|<a href="./cb_scripts/move_folder_files.py">cb\_scripts/move\_folder\_files.py</a>|Move files to another folder.|
|<a href="./cb_scripts/mta_service.py">cb\_scripts/mta\_service.py</a>|Python Script to get the status of MTA Service.|
|<a href="./cb_scripts/n_digit_pi.py">cb\_scripts/n\_digit\_pi.py</a>|Find Pi to the nth digit.|
|<a href="./cb_scripts/nameo/app.py">cb\_scripts/nameo/app.py</a>|No docstring provided.|
|<a href="./cb_scripts/nameo/ball.py">cb\_scripts/nameo/ball.py</a>|Bingo ball class.|
|<a href="./cb_scripts/nameo/bingo_card.py">cb\_scripts/nameo/bingo\_card.py</a>|Bingo card generator.|
|<a href="./cb_scripts/nameo/caller.py">cb\_scripts/nameo/caller.py</a>|Bingo caller.|
|<a href="./cb_scripts/nameo/drum.py">cb\_scripts/nameo/drum.py</a>|Bingo Drum class.|
|<a href="./cb_scripts/nameo/main.py">cb\_scripts/nameo/main.py</a>|Nameo main.|
|<a href="./cb_scripts/next_prime_number.py">cb\_scripts/next\_prime\_number.py</a>|Next Prime Number.|
|<a href="./cb_scripts/nums_square_cube.py">cb\_scripts/nums\_square\_cube.py</a>|Squares and Cubes for a range of numbers.|
|<a href="./cb_scripts/nyj_live_score.py">cb\_scripts/nyj\_live\_score.py</a>|Get the New York Jets schedule and scores of a season from NFL.com.|
|<a href="./cb_scripts/packtpub_free_learning.py">cb\_scripts/packtpub\_free\_learning.py</a>|Packt Free Learning book.|
|<a href="./cb_scripts/ping_scan.py">cb\_scripts/ping\_scan.py</a>|Ping Scan|
|<a href="./cb_scripts/prime_factorization.py">cb\_scripts/prime\_factorization.py</a>|Prime Factorization.|
|<a href="./cb_scripts/print_file_contents.py">cb\_scripts/print\_file\_contents.py</a>|Print file contents.|
|<a href="./cb_scripts/print_months.py">cb\_scripts/print\_months.py</a>|Print the calendars for last, this, and next|
|<a href="./cb_scripts/programming_quotes.py">cb\_scripts/programming\_quotes.py</a>|Programming Quotes.|
|<a href="./cb_scripts/qb_rating.py">cb\_scripts/qb\_rating.py</a>|NFL Quarterback Rating.|
|<a href="./cb_scripts/rain.py">cb\_scripts/rain.py</a>|Rain. Tell if rain is in forecast.|
|<a href="./cb_scripts/random_name.py">cb\_scripts/random\_name.py</a>|Random Name - Generate a random name.|
|<a href="./cb_scripts/random_password_gen.py">cb\_scripts/random\_password\_gen.py</a>|Class-based random password generator using secrets and string.|
|<a href="./cb_scripts/random_quote.py">cb\_scripts/random\_quote.py</a>|Random Quote: Pick a Quote at random from a text file.|
|<a href="./cb_scripts/readme.py">cb\_scripts/readme.py</a>|Generate the README.md file for the repo.|
|<a href="./cb_scripts/remove_common_words.py">cb\_scripts/remove\_common\_words.py</a>|Remove common words from text.|
|<a href="./cb_scripts/remove_pyc.py">cb\_scripts/remove\_pyc.py</a>|Search and remove pyc files.|
|<a href="./cb_scripts/replace_x.py">cb\_scripts/replace\_x.py</a>|Replace all code letters with X.|
|<a href="./cb_scripts/rock_paper_scissors.py">cb\_scripts/rock\_paper\_scissors.py</a>|Rock, Paper, scissors.|
|<a href="./cb_scripts/roll_dice.py">cb\_scripts/roll\_dice.py</a>|Roll a die.|
|<a href="./cb_scripts/salutation.py">cb\_scripts/salutation.py</a>|Salutation.|
|<a href="./cb_scripts/screenshot.py">cb\_scripts/screenshot.py</a>|Take a Screenshot.|
|<a href="./cb_scripts/sieve_of_eratosthenes.py">cb\_scripts/sieve\_of\_eratosthenes.py</a>|Sieve of Eratosthenes.|
|<a href="./cb_scripts/site_checker.py">cb\_scripts/site\_checker.py</a>|Site Checker.|
|<a href="./cb_scripts/sitstand.py">cb\_scripts/sitstand.py</a>|Script to tell me to Sitdown and Standup throughout the day.|
|<a href="./cb_scripts/sort_clipboard.py">cb\_scripts/sort\_clipboard.py</a>|Sort Clipboard using pyperclip.|
|<a href="./cb_scripts/sort_clipboard_subprocess.py">cb\_scripts/sort\_clipboard\_subprocess.py</a>|Sort clipboard using subprocess module.|
|<a href="./cb_scripts/sorting/bubble_sort.py">cb\_scripts/sorting/bubble\_sort.py</a>|Bubble Sort.|
|<a href="./cb_scripts/sorting/insertion_sort.py">cb\_scripts/sorting/insertion\_sort.py</a>|Insertion Sort.|
|<a href="./cb_scripts/sorting/merge_sort.py">cb\_scripts/sorting/merge\_sort.py</a>|Merge Sort.|
|<a href="./cb_scripts/stpatty.py">cb\_scripts/stpatty.py</a>|St.Patrick's Day blessing.|
|<a href="./cb_scripts/superbowl_numbers.py">cb\_scripts/superbowl\_numbers.py</a>|Get the numbers for the superbowl box pools.|
|<a href="./cb_scripts/swapi.py">cb\_scripts/swapi.py</a>|Python Generator - Crawl Star Wars API (swapi.io).|
|<a href="./cb_scripts/time_since.py">cb\_scripts/time\_since.py</a>|Time since a given date.|
|<a href="./cb_scripts/time_zone.py">cb\_scripts/time\_zone.py</a>|Time Zone - Resolve what time is it?|
|<a href="./cb_scripts/timetogo.py">cb\_scripts/timetogo.py</a>|Time to go.|
|<a href="./cb_scripts/today_holiday.py">cb\_scripts/today\_holiday.py</a>|Today Holiday?|
|<a href="./cb_scripts/traffic_light.py">cb\_scripts/traffic\_light.py</a>|Traffic light simulation.|
|<a href="./cb_scripts/tw.py">cb\_scripts/tw.py</a>|Wrapper for textwrap module.|
|<a href="./cb_scripts/two_sum.py">cb\_scripts/two\_sum.py</a>|Two Sums.|
|<a href="./cb_scripts/unlock.py">cb\_scripts/unlock.py</a>|Unlock code.|
|<a href="./cb_scripts/uplink/github.py">cb\_scripts/uplink/github.py</a>|GitHub consumer using uplink package.|
|<a href="./cb_scripts/url_shortener.py">cb\_scripts/url\_shortener.py</a>|Shorten URLs using TinyURL.|
|<a href="./cb_scripts/useful_commands.py">cb\_scripts/useful\_commands.py</a>|Useful commands.|
|<a href="./cb_scripts/useful_information.py">cb\_scripts/useful\_information.py</a>|Useful Information.|
|<a href="./cb_scripts/virtualenv_env_requirements.py">cb\_scripts/virtualenv\_env\_requirements.py</a>|List Virtual Environment Python versions.|
|<a href="./cb_scripts/weather.py">cb\_scripts/weather.py</a>|Weather from weather.gov.|
|<a href="./cb_scripts/weather_forecast/__init__.py">cb\_scripts/weather\_forecast/\_\_init\_\_.py</a>|Weather from OpenWeatherMap.|
|<a href="./cb_scripts/weekday_wrapper.py">cb\_scripts/weekday\_wrapper.py</a>|Useful Weekday wrappers.|
|<a href="./cb_scripts/what_next.py">cb\_scripts/what\_next.py</a>|What next?|
|<a href="./cb_scripts/windows_idletime.py">cb\_scripts/windows\_idletime.py</a>|Windows Idletime - move mouse on idle time.|
|<a href="./cb_scripts/word_count.py">cb\_scripts/word\_count.py</a>|Count words and the three most common ones.|
|<a href="./cb_scripts/wordle_starter.py">cb\_scripts/wordle\_starter.py</a>|Wordle word starter.|
|<a href="./cb_scripts/words_per_minute.py">cb\_scripts/words\_per\_minute.py</a>|Calculate the words per minute of text.|
|<a href="./cb_scripts/youtube.py">cb\_scripts/youtube.py</a>|YouTube utilities.|

