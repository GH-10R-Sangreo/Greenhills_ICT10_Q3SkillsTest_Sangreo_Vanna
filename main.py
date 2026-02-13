from pyscript import display, document


def sign_up(e):

    document.getElementById('error').innerHTML = ' '
    document.getElementById('output').innerHTML = ' '

    username = document.getElementById('user').value
    password = document.getElementById('pass').value

    if username == "" and password == "":
        display(f'Please create both username and password.', target='error')

    elif username == "" and password != "":
        display(f'Please create a username.', target='error')

    elif username != "" and password == "":
        display(f'Please create a password.', target='error')

    elif len(username) < 7:
        display(f'Username must be 7 characters long.', target='error')

    elif len(password) < 10:
        display(f'Password must be 10 characters long.', target='error')

    elif not any(c.isalpha() for c in password):
        display(f'Password must contain at least one (1) letter.', target='error')

    elif not any(c.isdigit() for c in password):
        display(f'Password must contain at least one (1) number.', target='error')

    else:
        display(f'Your account has been made!', target='output')
