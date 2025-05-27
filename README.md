# ProLaps guide

This is a guide/manual/log of what I am doing here.

## How do I... 

### ...build and start this project?

![McFly starting the Delorean.](https://media0.giphy.com/media/v1.Y2lkPTc5MGI3NjExdmVwY2NmczVjb2E5M3NqeHhxMzUxYWZjMG4xbmZhZ3locnpjNm5kOSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/bz8PnQIZSD4RtU3Ckv/giphy.gif)

For now, all you need to do is install the dependencies and then run the app. As for the environment, consider using [pyenv](https://github.com/pyenv/pyenv). The `.python-version` file in the root of this project has `venv-prolaps` for the virtualenv activation, so using it would be quite convenient.

So basically, you just:

1. (Optional.) Install pyenv, create the virtualenv. Python version is `3.13.3`.
2. Run `pip install -r requirements.txt`.
3. Once the dependencies are installed, launch the thing: `fastapi dev app/main.py`.

That's it! For now. If it gets too complex later or I actually get to deploying, it'll be even simpler, because I will pack everything in a container, and all you'll need is Docker.

### ...add a new model with this architecture?

Isolation of responsibilities comes with duplication and moderate complection. So here's what one has to do to add a new model:

1. Define the model's fields, its blueprint in `/domain/models`.

2. Now we want to actually be able to save it. Which calls for creating that model in `/infrastructure/.../models` (the ellipsis stands for the tech name, for example - SQLAlchemy).

3. We defined the schema in our ORM, but we can't operate that model. So we create a repository blueprint (protocol) in `/domain/repositories`.

4. Now go and implement your repository in `/infrastructure/.../repositories`. Actual code now, not just an interface.

5. So we pretty much have everything ready to write actual logic, so we do just that: go to `/domain/services` and write "`while True: sleep(10)`" to win in this life.


## What does this thing do?

This application is what I call a "garage project": I work on it in my free time, try to overengineer it to my heart's content and generally explore best practices, as well as refresh my memories on the stack (and learn new stuff).

The general purpose of this app is to be an issue tracker of sorts for your vehicle. Maintenance, repairs, TODOs and so on - instead of jotting it down somewhere, or forgetting about it altogether, I want the driver to just add a new entry on whatever problem or maintenance they have done, so 'tis securely stored for later, in case they need it.

## What is with this architecture?

As said above, I am trying to use this project, among other things, to improve my code writing skills. So for that goal, I have decided to make it have a "plug-in" style architecture, where every tech I use is like a NES cartridge: you can swap it out with another one, and it'll still work as before (as stated in [LSP](https://en.wikipedia.org/wiki/Liskov_substitution_principle) principle of [SOLID](https://en.wikipedia.org/wiki/SOLID)). So, in this section I'll try to log what and why I did with the project structure.

### Folder explanations:

The descriptions will be in alphabetical order, and the paths witll start with a slash, but those are not absolute paths, all paths are relative to the project root (e.g. `/app` means <br> `~/whatever_location/projects/pro-laps/app`). Stating the obvious here, but better overexplain, than play guessing games later.

* `/app` - this is where it all converges. This folder acts as the controller part of the application, importing and utilising everything we create and add to the project, and working as the entrypoint to our creation. We initialise our server here, import whatever business logic functions we need to call (but there is no actual business logic itself here), call it, and return the result as a REST API response.

* `/core` - as of now, it just holds the `settings.py` file, which is empty. Since we are going at a modest pace, in the observable future it might have some constants in it, the DB config, maybe some secret loading. It might grow later, and when it happens, I will update this entry.

* `/domain` - this is where our "interfaces" are. Protocols for the Repositories, blueprints for the Entities... And that is it for now. Aside from that, it also contains our **business logic** (`/domain/services`). Need to calculate how much time is left before your engine blows up because you bolted on a tank of pure oxygen to your intake manifold? Services is where it will go (the business logic, not your engine).

* `/infrastructure` - it holds the "foreign objects" in this app. Whatever side library we use, it goes in here. Prime example is SQLAlchemy or any other database interacting tool, Redis for instance. The reason they are kept separately is to keep it, is [SOLID](https://en.wikipedia.org/wiki/SOLID)'s [ISP](https://en.wikipedia.org/wiki/Interface_segregation_principle), [DIP](https://en.wikipedia.org/wiki/Dependency_inversion_principle) and [OCP](https://en.wikipedia.org/wiki/Open%E2%80%93closed_principle) principles. We keep those isolated, which enables us to plug in different technologies for whatever tasks we have. The artifacts of those technologies will never leave `/infrastructure`. All they do is return objects in a predetermined format, like the Repositories: SQLAlchemy repo will never return an SQLAlchemy object. If you query a vehicle, you get a Vehicle **entity**, an object described in `/domain`, not the DBVehicle (which is the Alchemy's internal definition for your model).

* `/tests` - we write `assertTrue(True)` here to make sure our app performs as expected. Don't forget to use `coverage` in order to never miss a rogue code block.

## Weird stuff and problems

I decided to list weird, unusual and problematic moments of this project as well.

### The models' duplication

> "*You can't sit in two chairs...*"

I have learned that in clean architecture, to get the separation of responsibilities, you pay with some duplication. 

1. When you define a model to work with, you have at least two declarations: your "truth", the Domain Entity. 'Tis written in pure Python, and generally if it is just a bunch of fields, you declare a dataclass and be done with it.

2. For the purposes of persistence, you have to declare the model in your ORM. It might and most likely will be a slightly different variation, since its fields now have to be declared as the column of your database model, not just a dataclass.

3. (Optional.) If you are using FastAPI, you want schemas for your return types. That means declaring entity schemas in the `/app` section (in this case), which will - once again - have similar fields, but in this case the difference is these schemas are more like the types in TypeScript (duh, Pydantic is a typing library, after all). It is not just unnecessary, it's a bad practice to define all fields in one schema. Instead, you define *only* the fields which are required for a given context. Is this a GET endpoint, which returns an object from the database? Define all fields. Is this a POST endpoint to create a new entry? It doesn't need an ID. Your usernames are not allowed to be changed? Your PUT endpoint won't need neither ID nor username.

4. (Only for engineering insanity, like this project.) I intend to learn about ORMs. This means I will add more than just SQLAlchemy, eventually. Which means I am going to have quadruple declarations for my models. While it *is* absolute madness, I only do it for educational purposes, and obviously, a real project wouldn't have that much.

