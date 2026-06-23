# ByteBites Tinker Activity

## Overview

ByteBites is a simple campus food ordering system built as part of the CodePath AI110 Tinker Activity.

The project uses object-oriented programming principles to model the core components of a food ordering application and demonstrates an AI-assisted development workflow using GitHub Copilot.

## Features

* Customer management
* Food item catalog
* Menu category filtering
* Order creation and total cost calculation
* Automated testing with pytest

## Project Structure

* `bytebites_spec.md` — project specification and candidate classes
* `ByteBites_Design_Reference.md` — AI guidance and design constraints
* `bytebites_design.md` — UML-style class diagram
* `models.py` — implementation of the ByteBites classes
* `test_bytebites.py` — automated tests

## Classes

### Customer

Stores customer information and purchase history.

### FoodItem

Represents a food or drink item with a name, price, category, and popularity rating.

### Menu

Stores a collection of food items and supports category filtering.

### Order

Stores selected food items and calculates the total order cost.

## Testing

Run the test suite with:

```bash
python3 -m pytest
```

Expected result:

```text
3 passed
```

## Technologies

* Python
* Git
* GitHub
* GitHub Copilot
* pytest
