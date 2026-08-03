# services/user_service.py

from repositories.user_repository import (
    add_user,
    get_user,
    update_first_name,
    update_last_name
)


def register_user(message):
    add_user(message.from_user)


def user_data(message):
    return get_user(message.from_user.id)


def save_first_name(message, first_name):
    update_first_name(message.from_user.id, first_name)


def save_last_name(message, last_name):
    update_last_name(message.from_user.id, last_name)