from drafter import *
from bakery import assert_equal
from dataclasses import dataclass

@dataclass
class State:
    message: str
    likes_dogs: bool

@route
def index(state: State) -> Page:
    return Page(state, [
        "Mr. Computer says:",
        state.message,
        Button("nm hbu", change_message),
        "Are you okay seeing pictures of dogs?",
        CheckBox("are_dogs_okay", state.likes_dogs),
        "You can use the button below to go see a picture",
        Button("View the picture", view_picture)
    ])

@route
def change_message(state: State) -> Page:
    state.message = "js chillin like a villian"
    return Page(state, [
        "Mr. Computer says:",
        state.message,
        "[>] Would you like to change the message?",
        TextBox("new_message", state.message),
        Button("Save", set_the_message)
    ])

@route
def set_the_message(state: State, new_message: str) -> Page:
    state.message = new_message
    return index(state)

@route
def view_picture(state: State, are_dogs_okay: bool) -> Page:
    if are_dogs_okay:
        url = "https://placedog.net/500/280?random"
    else:
        url = "https://placekitten.com/500/280?random"
    state.likes_dogs = are_dogs_okay
    return Page(state, [
        Image(url),
        Button("Return to the main page", index)
    ])



assert_equal(index(State("My message", True)),
    Page(State("My message", True), [
        "Mr. Computer says:",
        "My message",
        Button("nm hbu", change_message),
        "Are you okay seeing pictures of dogs?",
        CheckBox("are_dogs_okay", True),
        "You can use the button below to go see a picture",
        Button("View the picture", view_picture)
    ])
)

assert_equal(change_message(State("Old message", False)),
    Page(State("js chillin like a villian", False), [
        "Mr. Computer says:",
        "js chillin like a villian",
        "[>] Would you like to change the message?",
        TextBox("new_message", "js chillin like a villian"),
        Button("Save", set_the_message)
    ])
)

start_server(State("wsg gng", False))