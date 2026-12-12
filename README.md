Assignment 7 Netanel Peretz:

Task1:
-Runs only on push code to 'main' branch.
Checking out the repo code,setting up Python per selected versions(matrix),installing dependencies and running unittest for main.py(application).

task_cron:
-Runs every day at midnight via cron.
Checking out the repo code and printing out a message to logs.

Self-hosted runner:
Go to the repository settings in Github>Actions>Runners and create a new self hosted(linux).
Following the instructions to set it up for the first time and running it.
Making sure the workflows are now using "runs-on: self-hosted" and container based image to best match ubuntu version.
