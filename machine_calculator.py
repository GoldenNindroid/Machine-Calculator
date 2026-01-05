import math

def main_menu():
    """Display main menu and get user choice"""
    print("\n" + "="*50)
    print("SCIENCE OLYMPIAD MACHINES CALCULATOR")
    print("="*50)
    print("\n1.  LEVERS - Mass Ratios & Mechanical Advantage")
    print("2.  INCLINED PLANES")
    print("3.  PULLEYS")
    print("4.  WHEEL AND AXLE / GEARS")
    print("5.  SCREWS")
    print("6.  WEDGES")
    print("7.  WORK AND ENERGY")
    print("8.  EFFICIENCY")
    print("9.  FRICTION")
    print("10. FORCE AND MOTION")
    print("0.  EXIT")
    print("SECRET 11. GOOFY GOOBER SENTINEL")
    print("="*50)
    
    choice = input("\nEnter your choice (0-10): ")
    return choice

# ============== LEVERS ==============
def levers_menu():
    """Lever calculations"""
    print("\n--- LEVER CALCULATIONS ---")
    print("1. Calculate mass ratio from distances (m1/m2 = d2/d1)")
    print("2. Find unknown distance for balance")
    print("3. Calculate Ideal Mechanical Advantage (IMA)")
    print("4. Calculate Actual Mechanical Advantage (AMA)")
    print("5. Back to main menu")
    
    choice = input("\nChoice: ")
    
    if choice == '1':
        print("\nFor balanced lever: m1*d1 = m2*d2, so m1/m2 = d2/d1")
        d1 = float(input("Enter distance 1 from fulcrum (cm or m): "))
        d2 = float(input("Enter distance 2 from fulcrum (cm or m): "))
        ratio = d2 / d1
        print(f"\n✓ Mass ratio (m1/m2) = {ratio:.4f}")
        print(f"✓ As fraction: {ratio} ≈ {ratio:.2f}")
        
    elif choice == '2':
        print("\nUsing: F1*d1 = F2*d2")
        f1 = float(input("Enter force/mass 1: "))
        d1 = float(input("Enter distance 1 from fulcrum: "))
        f2 = float(input("Enter force/mass 2: "))
        d2 = (f1 * d1) / f2
        print(f"\n✓ Distance 2 = {d2:.4f} units")
        
    elif choice == '3':
        print("\nIMA = effort distance / load distance")
        de = float(input("Enter effort distance from fulcrum: "))
        dl = float(input("Enter load distance from fulcrum: "))
        ima = de / dl
        print(f"\n✓ Ideal Mechanical Advantage (IMA) = {ima:.4f}")
        
    elif choice == '4':
        print("\nAMA = Load Force / Effort Force")
        fl = float(input("Enter load force: "))
        fe = float(input("Enter effort force: "))
        ama = fl / fe
        print(f"\n✓ Actual Mechanical Advantage (AMA) = {ama:.4f}")

# ============== INCLINED PLANES ==============
def inclined_plane_menu():
    """Inclined plane calculations"""
    print("\n--- INCLINED PLANE CALCULATIONS ---")
    print("1. Calculate IMA (length/height)")
    print("2. Calculate required effort force")
    print("3. Calculate force components on incline")
    print("4. Back to main menu")
    
    choice = input("\nChoice: ")
    
    if choice == '1':
        length = float(input("Enter length of slope (m): "))
        height = float(input("Enter height of slope (m): "))
        ima = length / height
        angle = math.degrees(math.asin(height / length))
        print(f"\n✓ IMA = {ima:.4f}")
        print(f"✓ Angle = {angle:.2f}°")
        
    elif choice == '2':
        mass = float(input("Enter mass (kg): "))
        length = float(input("Enter length of slope (m): "))
        height = float(input("Enter height of slope (m): "))
        g = 9.8
        effort = (mass * g * height) / length
        print(f"\n✓ Effort force needed = {effort:.4f} N (without friction)")
        
    elif choice == '3':
        mass = float(input("Enter mass (kg): "))
        angle = float(input("Enter angle of incline (degrees): "))
        g = 9.8
        weight = mass * g
        parallel = weight * math.sin(math.radians(angle))
        perpendicular = weight * math.cos(math.radians(angle))
        print(f"\n✓ Weight = {weight:.4f} N")
        print(f"✓ Force parallel to slope = {parallel:.4f} N")
        print(f"✓ Force perpendicular to slope = {perpendicular:.4f} N")

# ============== PULLEYS ==============
def pulley_menu():
    """Pulley calculations"""
    print("\n--- PULLEY CALCULATIONS ---")
    print("1. Calculate IMA from number of supporting ropes")
    print("2. Calculate effort force needed")
    print("3. Back to main menu")
    
    choice = input("\nChoice: ")
    
    if choice == '1':
        ropes = int(input("Enter number of rope segments supporting the load: "))
        ima = ropes
        print(f"\n✓ IMA = {ima}")
        
    elif choice == '2':
        load = float(input("Enter load force (N): "))
        ropes = int(input("Enter number of supporting ropes: "))
        effort = load / ropes
        print(f"\n✓ Effort force needed = {effort:.4f} N (ideal)")

# ============== WHEEL AND AXLE / GEARS ==============
def wheel_axle_menu():
    """Wheel and axle / gear calculations"""
    print("\n--- WHEEL AND AXLE / GEARS ---")
    print("1. Calculate IMA (wheel and axle)")
    print("2. Calculate gear ratio")
    print("3. Back to main menu")
    
    choice = input("\nChoice: ")
    
    if choice == '1':
        rw = float(input("Enter radius of wheel/effort (m): "))
        ra = float(input("Enter radius of axle/load (m): "))
        ima = rw / ra
        print(f"\n✓ IMA = {ima:.4f}")
        
    elif choice == '2':
        driven = int(input("Enter teeth on driven gear: "))
        driving = int(input("Enter teeth on driving gear: "))
        ima = driven / driving
        velocity_ratio = driving / driven
        print(f"\n✓ IMA (gear ratio) = {ima:.4f}")
        print(f"✓ Velocity ratio = {velocity_ratio:.4f}")

# ============== SCREWS ==============
def screw_menu():
    """Screw calculations"""
    print("\n--- SCREW CALCULATIONS ---")
    radius = float(input("Enter radius of handle/effort (m): "))
    pitch = float(input("Enter pitch (distance between threads) (m): "))
    ima = (2 * math.pi * radius) / pitch
    print(f"\n✓ IMA = {ima:.4f}")

# ============== WEDGES ==============
def wedge_menu():
    """Wedge calculations"""
    print("\n--- WEDGE CALCULATIONS ---")
    length = float(input("Enter length of wedge (m): "))
    thickness = float(input("Enter thickness of wedge (m): "))
    ima = length / thickness
    print(f"\n✓ IMA = {ima:.4f}")

# ============== WORK AND ENERGY ==============
def energy_menu():
    """Work and energy calculations"""
    print("\n--- WORK AND ENERGY ---")
    print("1. Calculate work (W = F*d*cos(θ))")
    print("2. Calculate kinetic energy (KE = ½mv²)")
    print("3. Calculate potential energy (PE = mgh)")
    print("4. Back to main menu")
    
    choice = input("\nChoice: ")
    
    if choice == '1':
        force = float(input("Enter force (N): "))
        distance = float(input("Enter distance (m): "))
        angle = float(input("Enter angle between force and motion (degrees): "))
        work = force * distance * math.cos(math.radians(angle))
        print(f"\n✓ Work = {work:.4f} J")
        
    elif choice == '2':
        mass = float(input("Enter mass (kg): "))
        velocity = float(input("Enter velocity (m/s): "))
        ke = 0.5 * mass * velocity**2
        print(f"\n✓ Kinetic Energy = {ke:.4f} J")
        
    elif choice == '3':
        mass = float(input("Enter mass (kg): "))
        height = float(input("Enter height (m): "))
        g = float(input("Enter g (default 9.8 m/s²): ") or "9.8")
        pe = mass * g * height
        print(f"\n✓ Potential Energy = {pe:.4f} J")

# ============== EFFICIENCY ==============
def efficiency_menu():
    """Efficiency calculations"""
    print("\n--- EFFICIENCY ---")
    print("1. Calculate from AMA and IMA")
    print("2. Calculate from work (output/input)")
    print("3. Back to main menu")
    
    choice = input("\nChoice: ")
    
    if choice == '1':
        ama = float(input("Enter AMA: "))
        ima = float(input("Enter IMA: "))
        eff = (ama / ima) * 100
        print(f"\n✓ Efficiency = {eff:.2f}%")
        
    elif choice == '2':
        work_out = float(input("Enter work output (J): "))
        work_in = float(input("Enter work input (J): "))
        eff = (work_out / work_in) * 100
        print(f"\n✓ Efficiency = {eff:.2f}%")

# ============== FRICTION ==============
def friction_menu():
    """Friction calculations"""
    print("\n--- FRICTION ---")
    print("1. Calculate friction force (f = μN)")
    print("2. Calculate friction on horizontal surface")
    print("3. Calculate friction on incline")
    print("4. Back to main menu")
    
    choice = input("\nChoice: ")
    
    if choice == '1':
        mu = float(input("Enter coefficient of friction (μ): "))
        normal = float(input("Enter normal force (N): "))
        friction = mu * normal
        print(f"\n✓ Friction force = {friction:.4f} N")
        
    elif choice == '2':
        mu = float(input("Enter coefficient of friction (μ): "))
        mass = float(input("Enter mass (kg): "))
        g = 9.8
        normal = mass * g
        friction = mu * normal
        print(f"\n✓ Normal force = {normal:.4f} N")
        print(f"✓ Friction force = {friction:.4f} N")
        
    elif choice == '3':
        mu = float(input("Enter coefficient of friction (μ): "))
        mass = float(input("Enter mass (kg): "))
        angle = float(input("Enter angle (degrees): "))
        g = 9.8
        normal = mass * g * math.cos(math.radians(angle))
        friction = mu * normal
        print(f"\n✓ Normal force = {normal:.4f} N")
        print(f"✓ Friction force = {friction:.4f} N")

# ============== FORCE AND MOTION ==============
def motion_menu():
    """Force and motion calculations"""
    print("\n--- FORCE AND MOTION ---")
    print("1. Calculate force (F = ma)")
    print("2. Calculate weight (W = mg)")
    print("3. Calculate momentum (p = mv)")
    print("4. Resolve force into components")
    print("5. Back to main menu")
    
    choice = input("\nChoice: ")
    
    if choice == '1':
        mass = float(input("Enter mass (kg): "))
        accel = float(input("Enter acceleration (m/s²): "))
        force = mass * accel
        print(f"\n✓ Force = {force:.4f} N")
        
    elif choice == '2':
        mass = float(input("Enter mass (kg): "))
        g = float(input("Enter g (default 9.8 m/s²): ") or "9.8")
        weight = mass * float(g)
        print(f"\n✓ Weight = {weight:.4f} N")
        
    elif choice == '3':
        mass = float(input("Enter mass (kg): "))
        velocity = float(input("Enter velocity (m/s): "))
        momentum = mass * velocity
        print(f"\n✓ Momentum = {momentum:.4f} kg·m/s")
        
    elif choice == '4':
        force = float(input("Enter force magnitude (N): "))
        angle = float(input("Enter angle from horizontal (degrees): "))
        fx = force * math.cos(math.radians(angle))
        fy = force * math.sin(math.radians(angle))
        print(f"\n✓ Horizontal component (Fx) = {fx:.4f} N")
        print(f"✓ Vertical component (Fy) = {fy:.4f} N")

# ============== GOOFY GOOBER SENTINEL =================
def goofy_sentinel():
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,*(####(*,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,/&&&&&&&&&&&&&&&&&&&&(,,,,,,,,,,,,,,,,,,,,,,,,,,/%&&%%#(((((((/,,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,/&&&&&&&&&&&&%%((%&&&&&&&&&&%/,,,,,,,,,,,,,,,,,(&&&&&&&&&&&&&&&&%((((((,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,/&&&&&&&&*,,,,,,,,,,.,,,,,#&&&&&&&%,,,,,,,,,,,,,#&&&&&&&%/*(%%&&&&&&&&%(((((,,,,,,,,,,,,)")
    print("(,,,,,,,,,/&&&&&&%,,,,,,,,,,,,,,,,,,,,,,,*&&&&&&#,,,,,,,,,,&&&&&&,,,,,,,,,,,,,&&&&&&#((((,,,,,,,,,,,)") 
    print("(,,,,,,,,%&&&&&,,,,,,,,,,,,,,,,,,,,,,,,,,,,,&&&&&&,,,,,,,,&&&&&#.,,,,,,,,,,,,,,,&&&&&&(((,,,,,,,,,,,)") 
    print("(,,,,,,,%&&&&&,,,,,,,,,,#&&/,,,,,,,#&&&(,,,,,(&&&&&(%&%#(%&&&&%,,,,,,,,,,,,,,,,,,/&&&&&(/,,,,,,,,,,,)") 
    print("(,,,,,,,&&&&&,,,.,,,,,#&&&&&/,,,*&&&&&&&,,,,,,%&&&&&&&&&&&&&&&#,.,,,,,,,*%&&&,,,.,&&&&&((,,,,,,,,,,,)")
    print("(,,,,,,,&&&&&*,,,,,*&&&&&&&&&&&&&&&&&&&&&&&%&&&&&&&&&&&&&&&&&&&&&(,,,,,&&&&&&&&#,%&&&&&(,,,,,,,,,,,,)")
    print("(,,,,,,,*&&&&&&&&&&&&&&&&/&&&&&&&&((&&&&&&&&&&&&%,,,&&&&&,,*%&&&&&&&&&&&&&&&&&&&&&&&&&/,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,#&&&&&&&&&(,,,,,,,,,,,,,,,/%&&&&&&#,,,,,,&&&&&*,,,,,(&&&&&&&&&(((,*%&&&%,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,(&&&&&&&,,,,,,,,,&&&&&*,,,,,,,,#&&&&&&%((((*,,,,,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,*(&&&&&&%,,,,,,,,,,,%&&&&/,,,,,,,,,,*&&&&&&%((((,,,,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,(%&&&&&%,,,,,,,,,,,,,%&&&&%,,,,,,,,,,,,,&&&&&&#(((,,,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,,,,(&&&&&&,,,,,,,,,,,,,,,(&&&&%,,,,,,,,,,,,,,,&&&&&&(((,,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,,,#&&&&&/,,,,,,,,,,,,,,,,*&&&&&,,,,,,,,,,,,,,,,(&&&&&&&%(*,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,*%&&&&&,,,,,,,,,,,,,,,,*%&&&&&&&&&&/,,,,,,,,,,,,,&&&&&&&&&&&&,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,*&&&&&&&&&&&*,,,,,,,,,,,*&&&&&&&&&&&&&&&&&&&&&&%,,,,,,,,,*,(#%&&&&&,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,&&&&&&&&##(,,,,,,,,,/&&&&&&&&&&#,,,,,,,/%&&&&&&&&&&&&(,,,,,,,&&&&&%,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,&&&&&#,,,,,,,,,*&&&&&&&&&%,,,,,,,,,,,,,,,,,,*%&&&&&&&&&&&&%&&&&&#,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,&&&&&%,,,,,%&&&&&&&&(,,,,,,,,,,,,,,,,,,,,,,,,,,,,*%&&&&&&&&&&&(,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,&&&&&&(&&&&&&&&%,,,,,,,,,,,,,,,,,,,,,,,,,*&&&%,,,,,,,,%&&&&&(,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,*&&&&&&&&&&*,,,,,**,,,,,,,,,,,,,,,,,,,,,%&&&&(,,,,,*&&&&&&*,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,#&&&&&*,,,,,,&&&&&(,,,,,,,,,,,,,,,,,,,,,,,,,,,,#&&&&&&#,,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,,*&&&&&&*,,,,,(&&/,,,,,,,,,,,,,,,,,,,,,,,*(%&&&&&&&&*,,,,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,,,,#&&&&&&&&(*,,,,,,,,****(#%%&&&&&&&&&&&&&&&&&&&(,,,,,,,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,%&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&%#(/,,,,,,,,,,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,*%&&&&&&&&&&&&&#%%%(/*,,,,&&&&&((((((((/,,,,,,,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,&&&&&&&&&&,,,,,,,,,,,,,*&&&&&&%.*(((((((/,,,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,/&&&&&&&&%/,,,,,,,,,,,,,,,,.#&&&&&&&&/((((((((/,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,*(&&&&&&*,,,,,,,,,,,,,,,,,,,,,,,,..#&&&&&&&*((((((((*,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,*((&&&&&&*,,,.,,,.,,,.,,,,,,,.,,,.,,,.,,,&&&&&&&/*(((((((*,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,,,((((&&&&&%,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,&&&&&%((((((((/,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,/((((&&&&&(,,,,,,,,,,,,,,,,,,,,,,,,,,.,,,,,,,,,,,&&&&&&(((((((,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,(((((&&&&&(,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,&&&&&&&&&&&&*,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,(((((%&&&&%,,,&&&&&&,,,,,,,,,,,,,,,,,,,.,,,#&&&&&&&&&&&&&&#,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,(((((&&&&&,&&&&&&&&&&&&,,,,,,,,,,,,,,,,,%&&&&&&&&&&%&&&&&&*,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,(((((&&&&&&&&&&&&&&&&&&&&(,,,,,,,,,,,&&&&&&&&#%&&&&#,,,,,,,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,*//&&&&&&&&&&&&&((&&&&&&&&*,,,,&&&&&&&&&#((((&&&&&,,,,,,,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,,,/&&&&&#(&&&&&(#&&&&&&&&&&&&&&&&&&&&&&&&&(((&&&&&,,,,,,,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,*&&&&&((&&&&&,*,%&&&&&&&#,*%&&&&&%(((&&&&&,,,,,,,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,*&&&&&#(#&&&&%,,,,*,,,,,,,,,&&&&&&((((%&&&&(,,,,,,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,&&&&&&&(((&&&&&&/,,,,,,,,*&&&&&&&&(((((#&&&&&&*,,,,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,#&&&##%&&&&&&&&&&&&&&&&&&&&&&&%(((*((((%&&&&&&(,,,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,,*#&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&%(/,(((((,,,*,,,,,,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,#&&&&&&&&&&&&&&&&&&&#(((*,,,,,,,,,,,,,,(&&&&&&&%((((,,,,,,,,,,,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,/&&&&&&&&&&&&&%(((/*,,,,,,,,,,,,,,,,,,,,,,,,,,,/&&&&&&&&%((,,,,,,,,,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,%&&&&%((/,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,&&&&&&&&&#(,,,,,,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,%&&&&&&&%,,,,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,#&&&&&&&%,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,(&&&&(,,,,,,,,,,,,,,,,,)")
    print("(,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,)")
# ============== MAIN PROGRAM ==============
def main():
    """Main program loop"""
    while True:
        choice = main_menu()
        
        if choice == '1':
            levers_menu()
        elif choice == '2':
            inclined_plane_menu()
        elif choice == '3':
            pulley_menu()
        elif choice == '4':
            wheel_axle_menu()
        elif choice == '5':
            screw_menu()
        elif choice == '6':
            wedge_menu()
        elif choice == '7':
            energy_menu()
        elif choice == '8':
            efficiency_menu()
        elif choice == '9':
            friction_menu()
        elif choice == '10':
            motion_menu() 
        elif choice == '11':
            goofy_sentinel()
        elif choice == '0':
            print("\n may goober bless you!")
            break
        else:
            print("\n❌ Invalid choice. \nmay squish have mercy on you...")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()