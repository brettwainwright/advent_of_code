
def solve_part_one(program: str, waypoint_map: str):
    
    distance_traveled = 0
    start_position = 0
    map_length: int = len(waypoint_map)
    program_length: int = len(program)

    for step, search in enumerate(program, start=1):

        for position, map in enumerate(waypoint_map):
            if position > start_position and search == map:
                start_position = position
                distance_traveled = position
                print(f"{search}, {distance_traveled=}, {start_position=}, {map=}")
                break

    print(f"{map_length=}")
    print(f"{program_length=}")
    print(f"{distance_traveled=}")
    print('')
    


if __name__ == '__main__':
        
    ex_one = "obbvb"
    ex_two = "roygbv"
    ex_three = "vbgyor"
    ex_four = "vvvvvv"

    actual: str = ""
    with open('input.txt', 'r') as f:
        actual = f.readline().strip()

    waypoint_step = "roygbv"
    waypoint_map: str = waypoint_step*7

    # solve_part_one(program=ex_one, waypoint_map=waypoint_map)
    # solve_part_one(program=ex_two, waypoint_map=waypoint_map)
    # solve_part_one(program=ex_three, waypoint_map=waypoint_map)
    # solve_part_one(program=ex_four, waypoint_map=waypoint_map)
    # solve_part_one(program=actual, waypoint_map=waypoint_map)

    basic = "vrvbvg"
    optimized = "rvvvbg"

    # print(waypoint_step*2)



    solve_part_one(program=basic, waypoint_map=waypoint_map)