# hold-my-cart

## About
Group order rule checks for 2 to 6 people with a 100 SAR minimum order and an `on_hold` status below 100 SAR.

## How to use it
1. Import `can_create` and `order_status` from `rules.py`.
2. Pass the number of people and total in SAR to `can_create(people, total_sar)`.
3. Pass the total in SAR to `order_status(total_sar)` to check whether the order is `ready` or `on_hold`.

## How to add a change
1. Create a branch from an issue using your name.
2. Commit your edits and open a pull request containing `Closes #<issue_number>`.
3. Have a teammate leave review comments, approve, and merge the PR.

## Team
- Product Owner: Rahaf Raed Al-Mutairi (@rahafr123)
- Software Developer: Seba Turki Al Farhan (@Idkbrolmaolol)
- QA Tester: Dareen Abduallah Alzaidy (@dareen1alzaidy)
- QA Engineer: TBD
