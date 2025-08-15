# DataCamp Course Files

This repository contains a collection of projects and files from various DataCamp courses.

## Getting Started

To set up the development environment, you can use the `make setup` command. This will create a Python virtual environment and install all the necessary dependencies.

### Prerequisites

- Python 3.x
- `make`

### Setup

Run the following command from the root of the project to create the virtual environment and install the required packages:

```bash
make setup
```

This command will:
1.  Create a virtual environment in a `.venv` directory.
2.  Activate the virtual environment.
3.  Upgrade `pip` to the latest version.
4.  Install the dependencies listed in `requirements.txt` and `requirements-dev.txt`.

Once the setup is complete, you can activate the virtual environment to run the course files:

```bash
source .venv/bin/activate
