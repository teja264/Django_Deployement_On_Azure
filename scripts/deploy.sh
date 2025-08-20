#!/usr/bin/env bash

# Activate the virtual environment
source ~/venv/bin/activate

# cd into project code
cd /var/www/devsearch

# pull the latest codebase
git pull

# install the app dependencies
pip install -r requirements.txt

# run the database migration
python manage.py migrate

# run the collect static command
python manage.py collectstatic --no-input

# put all other commands that require for specific app

# deactivate venv
deactivate

# reload nginx
sudo systemctl reload nginx

# restart gunicorn
sudo systemctl restart gunicorn
