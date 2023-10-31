from collections import deque
from copy import deepcopy
from typing import Deque, Dict, Generic, List, Set, Tuple, TypeVar
from stack_queue import Stack, Queue

T = TypeVar("T")
    
# U2 Project: Maze Adventure Solver
# **************************************************
# Welcome to the Maze Adventure, a labyrinth where you have to help the user find the path of shortest 
# duration to get from a start room to an end room. Implement the Maze class, which stores a maze in the form of a 
# dictionary of rooms with properties on them and finds a path through in the method solve_maze. This project
# also comes with an optional extension for the more adventurous where you need to obtain items to unlock some 
# of the rooms.  Look for "Locked Room Extension" in the comments to know what is optional. 
# 
# The solver will use a classic Breadth First Search algorithm (see OneNote) and put your Stack, Queue, Set, and Map skills to the 
# test, which offers you this chilling challenge: to find a way out, muahaha!  Of course, there's always my way...
# https://studio.code.org/projects/applab/1WKMHhvvCKtuTaZMJKRqLK09DhGdKLQb3jOTy3Cye7E

# Constants for keys to the dictionaries
TARGET_ROOM = "target_room"
DISTANCE_TRAVELED = "distance_traveled"

# Helper Class: AdjacentRoomInfo (Note: you don't need to change this class)
# **************************************************
# A helper class that stores information about a room that connects to a MazeRoom object.  Lists of these will be
# passed into the constructor for a MazeRoom object
# room_name: the name of the room connected to the parent MazeRoom
# distance: how far (i.e. how many turns through the queue) you have to go to get to this room from the parent MazeRoom 
class AdjacentRoomInfo:
    def __init__(self, room_name:str, distance:int):
        self.room_name = room_name
        self.distance = distance

# Class: MazeRoom 
# **************************************************
# Stores the properties of a room in the maze
# adjacent_rooms (List[AdjacentRoomInfo]): A list containing of rooms you can get to from the current room with their distances
# item (optional str used for the Locked Room extension only): the item that is contained in the room if any
# required_item (optional str used for the Locked Room extension only): the item required to unlock the room if any
#
# Note: you can add whatever attributes you would like to this class.  It does not have to be limited to the parameters.
# Feel free to add things to this class as needed by your program!
class MazeRoom:
    def __init__(self, adjacent_rooms: List[AdjacentRoomInfo], item: str = None, required_item: str = None) -> None:
        #TODO: Implement constructor
        self.adjacent_rooms: List[AdjacentRoomInfo]=adjacent_rooms

# Class: Maze
# ***************************************************
# Stores the map and finds the shortest duration path. Special properties of the map:
#   -The map stores information about each room, including what rooms are connected to it and how long it
#    takes to get to that room.  Rooms can be large, so it takes more time to get to some rooms (see MazeRoom 
#    class description)
#   -You should not visit the same room more than once (unless you are doing the locked door extension)
#   -Some mazes are not solvable. In this case, the returned stack should be None
class Maze:

    # TODO: Constructor
    # ***************************************************
    # Parameters: 
    # maze: a dictionary of all the rooms in the labyrinth and their properties. Contains key/value pairs:
    #     Key: the name of the room
    #     Value: a MazeRoom object
    # start_room (str): the name of the room where you start
    # end_room(str): the name of the room you need to get to
    #
    # Note: you can add whatever attributes you would like.  It does not have to be limited to the parameters.
    def __init__(self, maze: Dict[str,MazeRoom], start_room: str, end_room: str) -> None: 
        self.maze: Dict[str,MazeRoom]=maze
        self.start_room:str=start_room
        self.end_room:str=end_room
        self.rooms_visited:set[str]=set()

    
    def count_rooms_can_visit(self, current_room:str)->Queue:
        if current_room==self.end_room:
            return(Queue())
        if current_room==self.start_room not in self.maze.keys():
            return(Queue())
        valid_rooms:Queue=Queue()
        mz_room_obj:MazeRoom=self.maze[current_room]
        for room_info in mz_room_obj.adjacent_rooms:
            if room_info.room_name not in self.rooms_visited:
                valid_rooms.enqueue(room_info.room_name)
        return valid_rooms

    def distance_to_room(self, starting_room:str, intended_room:str)->int:
        mz_room_obj:MazeRoom=self.maze[starting_room]
        for room_info in mz_room_obj.adjacent_rooms:
            if room_info.room_name==intended_room:
                return room_info.distance
        return -1 #we will never get here unless invalid room name (not in adjacent room)

        


    # TODO: solve_maze
    # ***************************************************
    # Finds the path of shortest distance to get from the start room to the end room, using a queue of stacks to do
    # breadth first search. 
    # Returns a stack of dictionaries representing the shortest path, with a dictionary representing the end room at 
    # the top of the stack and start room at the bottom. The dictionaries must include (but is not limited to) the following
    # key/value pairs:
    #       Key (str): "target_room" (represented by constant TARGET_ROOM) / Value (str): name of the room visited 
    #       Key (str): "distance_traveled" (represented by constant DISTANCE_TRAVELED)) / 
    #                       Value (int): the distance you traveled to get to this room
    # If there is no solution, this method returns None
    #
    # Important: Use deepcopy(object) to make separate copies of an object and all its inner components. Not using this
    # will cause dictionaries to be shared across stacks. ALSO, the start room should have 0 as its DISTANCE_TRAVELED.
    def solve_maze(self) -> Stack[Dict]:
        maze_paths_queue:Queue[Stack[Dict]]=Queue()#maze_paths_queue initialization 
        maze_stack=Stack()
        maze_stack.push({TARGET_ROOM: self.start_room, DISTANCE_TRAVELED: 0, "cycles_left":0}) 
        maze_paths_queue.enqueue(maze_stack)#max_paths_queue initialization over
        while True:
            process_room_stack:Stack[Dict]=maze_paths_queue.dequeue()            
            if((process_room_stack.peek())["cycles_left"]>1):
                path_but_closer:Stack[Dict]=deepcopy(process_room_stack)
                path_but_closer.peek()["cycles_left"]-=1
                maze_paths_queue.enqueue(path_but_closer)
            else: #0 or 1 (0 for starting room)
                if (process_room_stack.peek()[TARGET_ROOM]==self.end_room) and (process_room_stack.peek()["cycles_left"]==1):
                    return process_room_stack
                self.rooms_visited.add((process_room_stack.peek())[TARGET_ROOM])
                self.start_room=(process_room_stack.peek())[TARGET_ROOM]
                valid_rooms_list:Queue=self.count_rooms_can_visit(self.start_room) #now we can go through the further possibilities          
                while(not valid_rooms_list.is_empty()):
                    split_path:Stack[Dict]=deepcopy(process_room_stack)
                    temp_room_name:str=valid_rooms_list.dequeue()
                    split_path.push({TARGET_ROOM:temp_room_name, DISTANCE_TRAVELED: self.distance_to_room(self.start_room, temp_room_name), "cycles_left": self.distance_to_room(self.start_room, temp_room_name)}) #pushing 1 dictionary with 2 keys and values to stack
                    maze_paths_queue.enqueue(split_path) #enqueing stack to queue
                if maze_paths_queue.is_empty():
                    return None
            
        
        




        
        



    # TODO (optional): implements_locked_room_extension (optional for Locked Room Extension only)
    # ***************************************************
    # Make this return True if you implemented code for the Locked Room extension to enable the tests. If you 
    # don't do the extension, keep this as is.
    def implements_locked_room_extension(self) -> bool:
        return False

# A="A"
# B="B"
# C="C"
# E="E"
#pseudocode testing
# map = {
#             "A" :  MazeRoom([AdjacentRoomInfo("B", 2),
#                 AdjacentRoomInfo("C", 2), AdjacentRoomInfo("Z", 3)]),
#             "B" :  MazeRoom([AdjacentRoomInfo("D", 1)]),
#             "C" :  MazeRoom([AdjacentRoomInfo("D", 2)]),
#             "D" : MazeRoom([AdjacentRoomInfo("E", 2), AdjacentRoomInfo("F", 2)]),
#             "E" :  MazeRoom([AdjacentRoomInfo("G", 3)]),
#             "F" :  MazeRoom([AdjacentRoomInfo("G", 2)]),
#             "Z" : MazeRoom([]),
#             "G" : MazeRoom([])
#         }
# map={"A" :  MazeRoom([AdjacentRoomInfo("B", 2)]),
#         "C" :  MazeRoom([AdjacentRoomInfo("D", 1)])}
# maze = Maze(map, "A", "D")
# solution = maze.solve_maze()
# print(solution)
# answer_front_queue=Queue()
# while not solution.is_empty():
#     answer_front_queue.enqueue(solution.pop())
# while not answer_front_queue.is_empty():
#     print(answer_front_queue.dequeue())
# print()
# print(f"from A to B {maze.distance_to_room(A,B)} steps")
# print(f"from A to C {maze.distance_to_room(A,C)} steps")
# print(f"from B to E {maze.distance_to_room(B,E)} steps")






