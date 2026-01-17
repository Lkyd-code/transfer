from rocketpy import Environment, SolidMotor, Rocket, Flight, CanardSet
import datetime

tomorrow = datetime.date.today() + datetime.timedelta(days=1)

def example():
    env = Environment(latitude=32.990254, longitude=-106.974998, elevation=1400)
    env.set_date(
        (tomorrow.year, tomorrow.month, tomorrow.day, 12)
    )  # Hour given in UTC time
    env.set_atmospheric_model(type="Forecast", file="GFS")
    env.info()

def example_edinburgh():
    env = Environment(
        latitude=55.9533,
        longitude=-3.1883,
        elevation=100
    )
    env.set_date(
        (tomorrow.year, tomorrow.month, tomorrow.day, 12)
    )  # Hour given in UTC time
    env.set_atmospheric_model(type="Forecast", file="GFS")

    altitude = 1500  # meters
    wind_speed = env.wind_speed(altitude)
    
    print(f"Wind speed at {altitude} m: {wind_speed} m/s")



if __name__=="__main__":
    example_edinburgh()

#need to look at it thoroughly, right now is just ChatGPT code copy pasted

def get_canard_aero(parameters):
    # RocketPy environment
    env = Environment(
        latitude=45.0, longitude=-120.0, elevation=0
    )
    env.set_atmospheric_model(type="standard_atmosphere", file=None)

    # Fake motor (you only need geometry, not thrust)
    motor = SolidMotor(
        thrust_source=lambda t: 0,
        burn_time=0.01,
        grain_number=1,
        grain_separation=0.01,
        grain_density=1,
        grain_outer_radius=0.01,
        grain_initial_inner_radius=0.005,
        grain_initial_height=0.01,
        nozzle_radius=0.01,
        throat_radius=0.005
    )

    # Rocket definition
    rocket = Rocket(
        motor=motor,
        radius=parameters['rocket_radius'],
        mass=parameters['dry_mass'],
        inertia=parameters['I_body'],
        cg=0.5,         # You can adjust this
        power_off_drag="path/to/drag.csv",
        power_on_drag="path/to/drag.csv"
    )

    # Add canards using RocketPy’s aerodynamic model
    canards = CanardSet(
        rocket=rocket,
        n=parameters['Num_cannards'],
        root_chord=parameters['canard_chord'],
        tip_chord=parameters['canard_chord'],
        span=parameters['canard_span'],
        sweep_angle=parameters['canard_sweep'],
        cant_angle=parameters['canard_cant'],
        position=parameters['canard_vertical_position']
    )
    rocket.add_canards(canards)

    # Compute coefficients
    CP = rocket.cp()
    stability_margin = rocket.static_margin()
    CN_alpha = rocket.CNa()

    return {
        "CP": CP,
        "CN_alpha": CN_alpha,
        "stability_margin": stability_margin
    }
