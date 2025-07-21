"""Module containing signals for django-auth-ldap."""
import django.dispatch

# Exported signals

# Allows clients to perform custom user population.
# Passed arguments: user, ldap_user
populate_user = django.dispatch.Signal()

# Allows clients to inspect and perform special handling of LDAPError
# exceptions. Exceptions raised by handlers will be propagated out.
# Passed arguments: context, user, exception
ldap_error = django.dispatch.Signal()

