from unittest import TestCase
from maze_adventure import MazeRoom, TARGET_ROOM, Maze, DISTANCE_TRAVELED, AdjacentRoomInfo

class maze_adventure_student_tests(TestCase):
    def setUp(self) -> None:
        return super().setUp()

    def validate_entry(self, stack, room_name, time):
        self.assertEqual(stack[TARGET_ROOM], room_name)
        self.assertEqual(stack[DISTANCE_TRAVELED], time)
######################
# Student Test Cases: In this project, you will need to come up with test 
# cases of your own to verify that your code works for the complex cases! 
# Unlike the last project, the test cases given to you only cover some very basic cases
# and will not cover all scenarios that need to work for this assignment. Write your 
# test cases below, using the comments for guidance!
#
# In addition to getting points for writing these, hidden test cases for these two scenarios
# will be run after you turn in the assignment as part of your score, so do your best 
# come up with some good tests:) 
######################

    # TODO: test_good_path_with_varied_distances
    # *************************************
    # Tests a more complex maze where the shortest path will go through multiple rooms
    # with distances that are greater than 1. A good test will include:
    #   - Distances greater than 1 in the maze structure
    #   - Loops to ensure that rooms are not visited more than once 
    #   - A shortest path that contains distances greater than 1 that may try to pass through
    #       the loop.
    # The solve_maze method should return a stack of dictionaries containing information on each room visited in the path
    def test_good_path_with_varied_distances(self):
        # create a dictionary with room names as keys and MazeRoom objects as values
       
        # create a Maze object from the dictionary, picking a start room and end room

        # call solve_maze and pop values off of the resulting stack. Check to make sure the rooms visited along with their 
        # corresponding distances are correct and ordered

        map = {
            "A" :  MazeRoom([AdjacentRoomInfo("B", 2),
                AdjacentRoomInfo("C", 2), AdjacentRoomInfo("Z", 3)]),
            "B" :  MazeRoom([AdjacentRoomInfo("D", 1)]),
            "C" :  MazeRoom([AdjacentRoomInfo("D", 2)]),
            "D" : MazeRoom([AdjacentRoomInfo("E", 2), AdjacentRoomInfo("F", 2)]),
            "E" :  MazeRoom([AdjacentRoomInfo("G", 3)]),
            "F" :  MazeRoom([AdjacentRoomInfo("G", 2)]),
            "Z" : MazeRoom([]),
            "G" : MazeRoom([])
        }
        maze = Maze(map, "A", "G")
        solution = maze.solve_maze()
        self.validate_entry(solution.pop(), "G", 2)
        self.validate_entry(solution.pop(), "F", 2)
        self.validate_entry(solution.pop(), "D", 1)
        self.validate_entry(solution.pop(), "B", 2)
        self.validate_entry(solution.pop(), "A", 0)


    # TODO: test_path_with_no_solution
    # *************************************
    # Tests a more complex maze where there is no path to get from the start room to end room.
    # A good test case will include:
    #   - Distances greater than 1 in the maze structure
    #   - Loops to ensure that rooms are not visited more than once
    #   - A path that has several segments in the path
    # The solve_maze method should return None if there is no solution.  
    def test_path_with_no_solution(self):
        # create a dictionary with room names as keys and MazeRoom objects as values
        map = {
            "A" :  MazeRoom([AdjacentRoomInfo("B", 3), AdjacentRoomInfo("C", 4)]),
            "C" :  MazeRoom([AdjacentRoomInfo("D", 2)]),
            "E" :  MazeRoom([AdjacentRoomInfo("F", 2)])
        }
        # create a Maze object from the dictionary, picking a start room and end room
        maze=Maze(map, "A", "F")
        # call solve_maze and make sure the result is None
        solution=maze.solve_maze()
        self.assertEqual(solution, None)