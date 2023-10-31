from unittest import TestCase
from maze_adventure import MazeRoom, TARGET_ROOM, Maze, DISTANCE_TRAVELED, AdjacentRoomInfo

class MazeAdventureTests(TestCase):
    def setUp(self) -> None:
        return super().setUp()

    def test_basic_path(self):
        map = {
            "A" :  MazeRoom([AdjacentRoomInfo("B", 1)]),
            "B" :  MazeRoom([AdjacentRoomInfo("A", 1)])
        }

        maze = Maze(map, "A", "B")
        solution = maze.solve_maze()
        self.validate_entry(solution.pop(), "B", 1)
        self.validate_entry(solution.pop(), "A", 0)
    
    def test_all_rooms_distance_1(self):
        map = {
            "A" :  MazeRoom([AdjacentRoomInfo("B", 1), 
                AdjacentRoomInfo("C", 1)]),
            "B" :  MazeRoom([AdjacentRoomInfo("D", 1), 
                AdjacentRoomInfo("A", 1)]),
            "C" :  MazeRoom([AdjacentRoomInfo("A", 1),
                AdjacentRoomInfo("E", 1)]),
            "D" :  MazeRoom([AdjacentRoomInfo("E", 1), 
                AdjacentRoomInfo("B", 1)]),
            "E" :  MazeRoom([AdjacentRoomInfo("D", 1)])
        }
        maze = Maze(map, "A", "E")
        solution = maze.solve_maze()
        self.validate_entry(solution.pop(), "E", 1)
        self.validate_entry(solution.pop(), "C", 1)
        self.validate_entry(solution.pop(), "A", 0)

    # def test_optional_ext_good_path_with_locks(self):
    #     map = {
    #         "A" : MazeRoom([AdjacentRoomInfo("B", 1), 
    #             AdjacentRoomInfo("C", 1), 
    #             AdjacentRoomInfo("M", 4)]),
    #         "B" :  MazeRoom([AdjacentRoomInfo("E", 3),
    #             AdjacentRoomInfo("D", 1),
    #             AdjacentRoomInfo("I", 3)]),
    #         "C" :  MazeRoom([AdjacentRoomInfo("F", 1)]),
    #         "D" :  MazeRoom([AdjacentRoomInfo("B", 1), 
    #             AdjacentRoomInfo("H", 2)]),
    #         "E" :  MazeRoom([AdjacentRoomInfo("D", 1), 
    #             AdjacentRoomInfo("H", 1)]),
    #         "F" :  MazeRoom([AdjacentRoomInfo("G", 1)]),
    #         "G" :  MazeRoom([AdjacentRoomInfo("M", 1)]),
    #         "H" :  MazeRoom([AdjacentRoomInfo("K", 1)]),
    #         "I" :  MazeRoom([AdjacentRoomInfo("B", 1)], item="KEY"),
    #         "J" :  MazeRoom([]),
    #         "K" :  MazeRoom([AdjacentRoomInfo("N", 1), 
    #             AdjacentRoomInfo("L", 1)], requires="KEY"),
    #         "L" :  MazeRoom([AdjacentRoomInfo("O", 1), 
    #             AdjacentRoomInfo("J", 1)]),
    #         "M" :  MazeRoom([AdjacentRoomInfo("G", 1)]),
    #         "N" :  MazeRoom([AdjacentRoomInfo("O", 1), 
    #             AdjacentRoomInfo("Q", 1)]),
    #         "O" :  MazeRoom([AdjacentRoomInfo("P", 1)]),
    #         "P" :  MazeRoom([AdjacentRoomInfo("Q", 1), 
    #             AdjacentRoomInfo("R", 1)]),
    #         "Q" :  MazeRoom([AdjacentRoomInfo("T", 1), 
    #             AdjacentRoomInfo("R", 1)]),
    #         "R" :  MazeRoom([AdjacentRoomInfo("T", 1)]),
    #         "T" :  MazeRoom([]),
    #     }

    #     maze = Maze(map, "A", "T")
    #     if maze.implements_locked_room_extension():
    #         solution = maze.solve_maze()
    #         self.validate_entry(solution.pop(), "T", 1)
    #         self.validate_entry(solution.pop(), "Q", 1)
    #         self.validate_entry(solution.pop(), "N", 1)
    #         self.validate_entry(solution.pop(), "K", 1)
    #         self.validate_entry(solution.pop(), "H", 2)
    #         self.validate_entry(solution.pop(), "D", 1)
    #         self.validate_entry(solution.pop(), "B", 1)
    #         self.validate_entry(solution.pop(), "I", 3)
    #         self.validate_entry(solution.pop(), "B", 1)
    #         self.validate_entry(solution.pop(), "A", 0)

    # def test_optional_ext_no_path_with_locks(self):
    #     map = {
    #         "A" : MazeRoom([AdjacentRoomInfo("B", 1), 
    #             AdjacentRoomInfo("C", 1), 
    #             AdjacentRoomInfo("M", 4)]),
    #         "B" :  MazeRoom([AdjacentRoomInfo("E", 3),
    #             AdjacentRoomInfo("D", 1),
    #             AdjacentRoomInfo("I", 3)]),
    #         "C" :  MazeRoom([AdjacentRoomInfo("F", 1)]),
    #         "D" :  MazeRoom([AdjacentRoomInfo("B", 1), 
    #             AdjacentRoomInfo("H", 2)]),
    #         "E" :  MazeRoom([AdjacentRoomInfo("D", 1), 
    #             AdjacentRoomInfo("H", 1)]),
    #         "F" :  MazeRoom([AdjacentRoomInfo("G", 1)]),
    #         "G" :  MazeRoom([AdjacentRoomInfo("M", 1)]),
    #         "H" :  MazeRoom([AdjacentRoomInfo("K", 1)]),
    #         "I" :  MazeRoom([AdjacentRoomInfo("B", 1)], item="KEY"),
    #         "J" :  MazeRoom([]),
    #         "K" :  MazeRoom([AdjacentRoomInfo("N", 1), 
    #             AdjacentRoomInfo("L", 1)], requires="KEY"),
    #         "L" :  MazeRoom([AdjacentRoomInfo("O", 1), 
    #             AdjacentRoomInfo("J", 1)]),
    #         "M" :  MazeRoom([AdjacentRoomInfo("G", 1)]),
    #         "N" :  MazeRoom([AdjacentRoomInfo("O", 1), 
    #             AdjacentRoomInfo("Q", 1)]),
    #         "O" :  MazeRoom([AdjacentRoomInfo("P", 1)]),
    #         "P" :  MazeRoom([AdjacentRoomInfo("Q", 1), 
    #             AdjacentRoomInfo("R", 1)]),
    #         "Q" :  MazeRoom([AdjacentRoomInfo("A", 1), 
    #             AdjacentRoomInfo("R", 1)]),
    #         "R" :  MazeRoom([AdjacentRoomInfo("A", 1)]),
    #         "T" :  MazeRoom([]),
    #     }

    #     maze = Maze(map, "A", "T")
    #     if maze.implements_locked_room_extension():
    #         solution = maze.solve_maze()
    #         self.assertIsNone(solution)

    def validate_entry(self, stack, room_name, time):
        self.assertEqual(stack[TARGET_ROOM], room_name)
        self.assertEqual(stack[DISTANCE_TRAVELED], time)