import logging

from django.contrib import messages
from django.contrib.auth.signals import (
    user_logged_in,
    user_logged_out,
    user_login_failed
)

logger = logging.getLogger(__name__)


def log_user_login(sender, request, user, **kwargs):
    logger.info("User logged in: user ID=%s", user.id)

    if request:
        messages.success(request, 'با موفقیت وارد حساب کاربری شدید.')


def log_user_logout(sender, request, user, **kwargs):
    if user:
        logger.info("User logged out: user ID=%s", user.id)

    if request:
        messages.success(request, 'با موفقیت از حساب کاربری خارج شدید.')


def log_failed_login(sender, credentials, request, **kwargs):
    logger.warning("Failed login attempt")

    if request:
        messages.error(request, 'نام کاربری یا رمز عبور اشتباه است.')


user_logged_in.connect(log_user_login)
user_logged_out.connect(log_user_logout)
user_login_failed.connect(log_failed_login)