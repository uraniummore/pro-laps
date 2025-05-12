# Prolaps guide

This is a guide/manual/log of what I am doing here.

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
