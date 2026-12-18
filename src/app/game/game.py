import arcade
import random
from entities.entity import *
from entities.towerTypes import TowerType
from configs.settings import *
from ui.ui import *

# Number keys 1-9 select tower types in the order they're listed in TowerType.
# Keys past the last tower type do nothing until more types are added.
TOWER_KEYS = [
    arcade.key.KEY_1, arcade.key.KEY_2, arcade.key.KEY_3,
    arcade.key.KEY_4, arcade.key.KEY_5, arcade.key.KEY_6,
    arcade.key.KEY_7, arcade.key.KEY_8, arcade.key.KEY_9,
]

levels = {
    # "paths" is a list of paths. Each path is a list of (x, y) coordinates
    # representing the turns on the map, from where enemies spawn to the exit.
    # When a map has more than one path, each enemy picks one at random.
    # "pathWeights" (optional) makes some paths more likely than others:
    # [3, 1] sends 3 enemies down the first path for every 1 down the second.
    #
    # The map image is stretched to fill the 1280 x 720 window, so all of these
    # are window coordinates. arcade's y-axis starts at the bottom of the
    # screen, so they are measured from the bottom-left corner of the map.
    1: {
        "map": "./resources/images/maps/map.gif",
        "paths": [
            [
                (0, 340), # spawn point (left side)
                (280, 340), # first turn (goes up)
                (280, 515), # second turn (goes right, across the top bridge)
                (1240, 515), # third turn (goes down)
                (1240, 340), # fourth turn (goes left)
                (1000, 340), # fifth turn (goes down)
                (1000, 245), # sixth turn (goes right)
                (1280, 245), # exit point (right side)
            ],
        ],
        "towerLocations": [
            # each spot is on open grass next to the path, in path order
            (136, 396), # above the entry road
            (295, 285), # grass just outside the bottom-left corner of the path
            (336, 576), # above the top-left corner
            (772, 616), # above the road, just before the top bridge
            (824, 460), # below the road, just before the top bridge
            (1028, 460), # below the road, just after the top bridge
            (1150, 420), # inside the right-hand loop
            (1176, 192), # below the exit road
        ],
        "enemyWaves": [
            {
                "startTime": 1,
                "phrases": [
                    {
                        "time": 0,
                        "enemyLevels": [1]
                    },
                    {
                        "time": 5,
                        "enemyLevels": [1,1]
                    },
                    {
                        "time": 10,
                        "enemyLevels": [1,1,1]
                    }
                ]
            },
            {
                "startTime": 15,
                "phrases": [
                    {
                        "time": 0,
                        "enemyLevels": [2]
                    },
                    {
                        "time": 5,
                        "enemyLevels": [2,1,1]
                    },
                    {
                        "time": 10,
                        "enemyLevels": [2,2,2]
                    }
                ]
            }
        ]
    },

    2: {
        # Enemies come up the road at the bottom, which splits in two around
        # the farm island. Both sides cross the river and meet again at the
        # exit at the top.
        "map": "./resources/images/maps/map2.png",
        "paths": [
            [   # left side, over the lower-left bridge
                (555, 0), # spawn point (bottom)
                (555, 150),
                (480, 215),
                (400, 250),
                (300, 280),
                (220, 320),
                (170, 400),
                (170, 480),
                (230, 550),
                (350, 600),
                (500, 630),
                (650, 650),
                (740, 690),
                (740, 720), # exit point (top)
            ],
            [   # right side, over the upper-right bridge
                (555, 0), # spawn point (bottom)
                (555, 150),
                (640, 190),
                (800, 195),
                (950, 210),
                (1100, 260),
                (1180, 340),
                (1190, 430),
                (1130, 500),
                (1000, 545),
                (900, 590),
                (800, 640),
                (740, 690),
                (740, 720), # exit point (top)
            ],
        ],
        # open grass next to the paths
        "towerLocations": [
            (320, 380), (400, 490), (560, 550), (740, 565), (590, 260), (960, 310),
            (390, 150), (720, 132), (990, 120), (1010, 650), (430, 670), (80, 370),
            (1030, 350), (1030, 420), (300, 470), (660, 240),
        ],
        "enemyWaves": [
            {
                "startTime": 1,
                "phrases": [
                    {
                        "time": 0,
                        "enemyLevels": [1, 2]
                    },
                    {
                        "time": 5,
                        "enemyLevels": [1, 1, 2, 2]
                    },
                    {
                        "time": 10,
                        "enemyLevels": [1,1, 2, 2, 2, 2, 2]
                    }
                ]
            },
            {
                "startTime": 15,
                "phrases": [
                    {
                        "time": 0,
                        "enemyLevels": [2, 3]
                    },
                    {
                        "time": 5,
                        "enemyLevels": [3, 3, 3]
                    },
                    {
                        "time": 10,
                        "enemyLevels": [3, 3, 3, 3, 3]
                    }
                ]
            }
        ]
    },

    3: {
        # Three ways in on the right and top, two ways out on the left.
        "map": "./resources/images/maps/map3.jpeg",
        "paths": [
            [   # from the top, down and around to the upper exit
                (680, 720), # spawn point (top)
                (680, 590),
                (580, 545),
                (460, 500),
                (400, 420),
                (300, 395),
                (0, 390), # exit point (left, upper)
            ],
            [   # from the right, along the middle road, then down to the lower exit
                (1280, 385), # spawn point (right, middle)
                (700, 390),
                (650, 330), # down the middle road
                (620, 240),
                (500, 210),
                (300, 235),
                (150, 215),
                (0, 200), # exit point (left, lower)
            ],
            [   # from the right, straight along the bottom road
                (1280, 205), # spawn point (right, bottom)
                (900, 205),
                (760, 180),
                (420, 200),
                (300, 235),
                (150, 215),
                (0, 200), # exit point (left, lower)
            ],
            [   # from the top, the long way round on the right, then down the middle
                (680, 720), # spawn point (top)
                (680, 580),
                (800, 545),
                (920, 520),
                (960, 440),
                (900, 400),
                (700, 390),
                (650, 330), # down the middle road
                (620, 240),
                (500, 210),
                (300, 235),
                (150, 215),
                (0, 200), # exit point (left, lower)
            ],
        ],
        "towerLocations": [
            # the dirt patches with signs on them in the map picture
            (553, 600), # top, either side of the top road
            (773, 600),
            (318, 460), # above the upper exit road
            (533, 470), # the middle island, top row
            (636, 470),
            (740, 470),
            (345, 325), # between the two exit roads
            (570, 340),
            (500, 282),
            (785, 345), # the right-hand field
            (783, 270),
            (895, 268),
            (708, 228),
            (850, 148), # below the bottom road
        ],
        "enemyWaves": [
            {
                "startTime": 1,
                "phrases": [
                    {
                        "time": 0,
                        "enemyLevels": [2, 2]
                    },
                    {
                        "time": 5,
                        "enemyLevels": [2, 2, 3]
                    },
                    {
                        "time": 10,
                        "enemyLevels": [2, 3, 3, 3]
                    }
                ]
            },
            {
                "startTime": 18,
                "phrases": [
                    {
                        "time": 0,
                        "enemyLevels": [3, 3]
                    },
                    {
                        "time": 5,
                        "enemyLevels": [3, 3, 4]
                    },
                    {
                        "time": 10,
                        "enemyLevels": [3, 4, 4, 4]
                    }
                ]
            }
        ]
    },

    4: {
        # One long S-shaped road from the top right to the left. A second road
        # comes in from the middle right, loops round the tip of the small
        # field in the middle and joins the S.
        "map": "./resources/images/maps/map4.jpeg",
        "paths": [
            [   # the whole S
                (1280, 555), # spawn point (right, top, by the skull)
                (1000, 565),
                (700, 560),
                (560, 545),
                (480, 510), # first bend (left)
                (450, 455),
                (480, 405),
                (560, 375),
                (700, 330),
                (820, 310),
                (920, 300),
                (965, 245), # second bend (right)
                (930, 195),
                (820, 180),
                (680, 205),
                (540, 240),
                (400, 270),
                (200, 282),
                (0, 285), # exit point (left)
            ],
            [   # from the middle right, round the tip of the middle field, then the rest of the S
                (1280, 385), # spawn point (right, middle)
                (1150, 395),
                (1000, 420),
                (800, 430),
                (700, 405),
                (640, 370), # round the tip of the middle field
                (700, 330),
                (820, 310),
                (920, 300),
                (965, 245), # second bend (right)
                (930, 195),
                (820, 180),
                (680, 205),
                (540, 240),
                (400, 270),
                (200, 282),
                (0, 285), # exit point (left)
            ],
        ],
        "towerLocations": [
            # the dirt patches with signs on them in the map picture
            (505, 590), # above the top road
            (625, 610),
            (610, 470), # the top field, between the top road and the middle
            (745, 495),
            (888, 495),
            (815, 375), # the middle field
            (515, 320), # the bottom field
            (645, 280),
            (775, 250),
            (405, 185), # below the bottom road
            (525, 150),
            (1000, 155),
        ],
        "enemyWaves": [
            {
                "startTime": 1,
                "phrases": [
                    {
                        "time": 0,
                        "enemyLevels": [2, 3]
                    },
                    {
                        "time": 5,
                        "enemyLevels": [3, 3, 3]
                    },
                    {
                        "time": 10,
                        "enemyLevels": [3, 3, 4, 4]
                    }
                ]
            },
            {
                "startTime": 18,
                "phrases": [
                    {
                        "time": 0,
                        "enemyLevels": [4, 4]
                    },
                    {
                        "time": 5,
                        "enemyLevels": [4, 4, 4]
                    },
                    {
                        "time": 10,
                        "enemyLevels": [4, 5, 5, 5]
                    }
                ]
            }
        ]
    },

    5: {
        # Two separate roads. One starts at the stone pillar (top right), goes
        # round the left side and along the bottom to the exit by the blue
        # shield. The other comes out of the cave on the right and runs along
        # the middle into the stone arch.
        "map": "./resources/images/maps/map5.png",
        "paths": [
            [   # from the pillar, the long way round
                (1110, 585), # spawn point (top right, by the pillar)
                (300, 585),
                (235, 555),
                (216, 500),
                (216, 270),
                (250, 225),
                (320, 170),
                (450, 152),
                (880, 152),
                (950, 190),
                (1000, 232),
                (1280, 232), # exit point (right, past the shield)
            ],
            [   # from the cave, into the arch
                (1120, 402), # spawn point (right, by the cave)
                (500, 402),
                (455, 380),
                (455, 335), # exit point (the stone arch)
            ],
        ],
        # the cave road is short, so send most enemies the long way round
        "pathWeights": [3, 1],
        # open ground next to the paths (the sign patches, where the map has them)
        "towerLocations": [
            (205, 590), (700, 505), (338, 410), (680, 330), (995, 325), (460, 220),
            (820, 222), (1080, 138), (910, 520), (120, 390), (170, 170), (1230, 320),
            (590, 470), (770, 470), (840, 470), (830, 320),
        ],
        "enemyWaves": [
            {
                "startTime": 1,
                "phrases": [
                    {"time": 0, "enemyLevels": [3, 3]},
                    {"time": 5, "enemyLevels": [3, 3, 3]},
                    {"time": 10, "enemyLevels": [3, 3, 4, 4]},
                ]
            },
            {
                "startTime": 19,
                "phrases": [
                    {"time": 0, "enemyLevels": [4, 4]},
                    {"time": 5, "enemyLevels": [4, 4, 4]},
                    {"time": 10, "enemyLevels": [4, 5, 5, 5]},
                ]
            },
        ]
    },

    6: {
        # Three ways in: the stone pillar (top left), the stone arch (bottom
        # left) and the end of the road by the hut. They all meet in the
        # middle and leave on the right, between the two blue shields.
        "map": "./resources/images/maps/map6.png",
        "paths": [
            [   # from the pillar
                (100, 605), # spawn point (top left, by the pillar)
                (280, 605),
                (330, 560),
                (400, 515),
                (560, 515),
                (600, 470),
                (640, 425),
                (900, 425),
                (1000, 470),
                (1060, 512),
                (1280, 512), # exit point (right, between the shields)
            ],
            [   # from the arch, up the middle road
                (290, 150), # spawn point (bottom left, the arch)
                (300, 225),
                (500, 235),
                (680, 240),
                (720, 300),
                (720, 380),
                (780, 420),
                (900, 425),
                (1000, 470),
                (1060, 512),
                (1280, 512), # exit point (right, between the shields)
            ],
            [   # from the hut, up the middle road
                (1030, 150), # spawn point (by the hut)
                (880, 150),
                (830, 200),
                (760, 240),
                (720, 300),
                (720, 380),
                (780, 420),
                (900, 425),
                (1000, 470),
                (1060, 512),
                (1280, 512), # exit point (right, between the shields)
            ],
        ],
        # open ground next to the paths (the sign patches, where the map has them)
        "towerLocations": [
            (570, 600), (1025, 600), (780, 515), (297, 430), (560, 330), (875, 330),
            (1000, 245), (580, 150), (1150, 420), (780, 130), (320, 650), (200, 110),
            (800, 350), (860, 480), (1070, 430), (930, 540),
        ],
        "enemyWaves": [
            {
                "startTime": 1,
                "phrases": [
                    {"time": 0, "enemyLevels": [3, 3]},
                    {"time": 5, "enemyLevels": [3, 3, 3]},
                    {"time": 10, "enemyLevels": [3, 3, 4, 4]},
                ]
            },
            {
                "startTime": 19,
                "phrases": [
                    {"time": 0, "enemyLevels": [4, 4]},
                    {"time": 5, "enemyLevels": [4, 4, 4]},
                    {"time": 10, "enemyLevels": [4, 5, 5, 5]},
                ]
            },
        ]
    },

    7: {
        # Two ways in (the gate at the top and the road on the right) and
        # one way out on the left.
        "map": "./resources/images/maps/map7.png",
        "paths": [
            [   # from the top gate, round the top and the left hairpin
                (900, 720), # spawn point (top gate)
                (900, 640),
                (820, 590),
                (600, 585),
                (300, 585),
                (160, 560),
                (140, 490),
                (230, 440),
                (340, 390),
                (300, 325),
                (150, 315),
                (0, 310), # exit point (left)
            ],
            [   # from the top gate, straight down the middle
                (900, 720), # spawn point (top gate)
                (900, 640),
                (820, 590),
                (730, 530),
                (715, 430),
                (700, 340),
                (500, 320),
                (250, 315),
                (0, 310), # exit point (left)
            ],
            [   # from the right, round the bottom loop
                (1280, 430), # spawn point (right)
                (1050, 428),
                (930, 400),
                (920, 330),
                (1050, 300),
                (1150, 270),
                (1150, 200),
                (1090, 150),
                (800, 150),
                (500, 160),
                (320, 190),
                (240, 240),
                (200, 295),
                (100, 312),
                (0, 310), # exit point (left)
            ],
        ],
        # open ground next to the paths (the sign patches, where the map has them)
        "towerLocations": [
            (340, 500), (470, 410), (720, 250), (920, 220), (920, 500), (1100, 360),
            (50, 220), (50, 410), (110, 640), (340, 680), (570, 680), (1230, 520),
            (570, 480), (570, 250), (720, 670), (640, 240), (410, 480), (790, 250),
        ],
        "enemyWaves": [
            {
                "startTime": 1,
                "phrases": [
                    {"time": 0, "enemyLevels": [4, 4]},
                    {"time": 5, "enemyLevels": [4, 4, 4]},
                    {"time": 10, "enemyLevels": [4, 4, 4, 4]},
                ]
            },
            {
                "startTime": 19,
                "phrases": [
                    {"time": 0, "enemyLevels": [4, 4]},
                    {"time": 5, "enemyLevels": [4, 4, 4]},
                    {"time": 10, "enemyLevels": [4, 5, 5, 5]},
                ]
            },
        ]
    },

    8: {
        # The castle courtyard. Enemies come from the bottom, left and right,
        # go round the grass islands and attack the castle gate at the top.
        "map": "./resources/images/maps/map8.png",
        "paths": [
            [   # from the bottom, left of the bottom island
                (640, 0), # spawn point (bottom)
                (640, 230),
                (400, 240),
                (340, 300),
                (400, 370),
                (640, 370),
                (640, 510),
                (640, 720), # exit point (castle gate)
            ],
            [   # from the bottom, right of the bottom island
                (640, 0), # spawn point (bottom)
                (640, 230),
                (880, 240),
                (940, 300),
                (880, 370),
                (640, 370),
                (640, 510),
                (640, 720), # exit point (castle gate)
            ],
            [   # from the left, up the left side
                (0, 230), # spawn point (left)
                (260, 232),
                (340, 300),
                (260, 370),
                (170, 420),
                (200, 500),
                (400, 512),
                (560, 515),
                (640, 560),
                (640, 720), # exit point (castle gate)
            ],
            [   # from the right, up the right side
                (1280, 230), # spawn point (right)
                (1020, 232),
                (940, 300),
                (1020, 370),
                (1110, 420),
                (1080, 500),
                (880, 512),
                (720, 515),
                (640, 560),
                (640, 720), # exit point (castle gate)
            ],
        ],
        # open ground next to the paths (the sign patches, where the map has them)
        "towerLocations": [
            (330, 440), (490, 440), (790, 440), (950, 440), (500, 305), (640, 305),
            (780, 305), (300, 600), (980, 600), (300, 140), (980, 140), (130, 305),
            (1150, 305), (530, 580), (760, 580),
        ],
        "enemyWaves": [
            {
                "startTime": 1,
                "phrases": [
                    {"time": 0, "enemyLevels": [4, 4]},
                    {"time": 5, "enemyLevels": [4, 4, 4]},
                    {"time": 10, "enemyLevels": [4, 4, 4, 4]},
                ]
            },
            {
                "startTime": 19,
                "phrases": [
                    {"time": 0, "enemyLevels": [4, 4]},
                    {"time": 5, "enemyLevels": [4, 4, 4]},
                    {"time": 10, "enemyLevels": [4, 5, 5, 5]},
                ]
            },
        ]
    },

    9: {
        # One long winding road from the right to the exit at the bottom,
        # between the two blue shields.
        "map": "./resources/images/maps/map9.png",
        "paths": [
            [   # the whole road
                (1280, 465), # spawn point (right)
                (1100, 470),
                (990, 490),
                (940, 530),
                (920, 600),
                (860, 630),
                (760, 620),
                (690, 580),
                (670, 510),
                (600, 480),
                (400, 470),
                (290, 440),
                (260, 390),
                (290, 340),
                (400, 335),
                (600, 335),
                (780, 330),
                (860, 290),
                (860, 240),
                (800, 210),
                (650, 190),
                (590, 160),
                (580, 100),
                (580, 0), # exit point (bottom, between the shields)
            ],
        ],
        # open ground next to the paths (the sign patches, where the map has them)
        "towerLocations": [
            (630, 395), (480, 395), (800, 520), (720, 265), (490, 240), (740, 130),
            (950, 210), (210, 280), (200, 470), (660, 670), (1050, 540),
        ],
        "enemyWaves": [
            {
                "startTime": 1,
                "phrases": [
                    {"time": 0, "enemyLevels": [4, 4]},
                    {"time": 5, "enemyLevels": [4, 4, 4]},
                    {"time": 10, "enemyLevels": [4, 4, 4, 4]},
                ]
            },
            {
                "startTime": 19,
                "phrases": [
                    {"time": 0, "enemyLevels": [4, 4]},
                    {"time": 5, "enemyLevels": [4, 4, 4]},
                    {"time": 10, "enemyLevels": [4, 5, 5, 5]},
                ]
            },
        ]
    },

    10: {
        # Enemies come in at the bottom and the right, and leave at the top
        # between the two blue shields.
        "map": "./resources/images/maps/map10.png",
        "paths": [
            [   # from the bottom, the long way round the left
                (720, 0), # spawn point (bottom)
                (720, 120),
                (640, 180),
                (450, 215),
                (260, 250),
                (200, 320),
                (200, 420),
                (260, 470),
                (400, 515),
                (600, 530),
                (800, 520),
                (880, 560),
                (910, 640),
                (910, 720), # exit point (top, between the shields)
            ],
            [   # from the bottom, up the middle
                (720, 0), # spawn point (bottom)
                (720, 120),
                (640, 180),
                (520, 220),
                (480, 300),
                (500, 380),
                (650, 400),
                (850, 410),
                (880, 480),
                (890, 560),
                (910, 640),
                (910, 720), # exit point (top, between the shields)
            ],
            [   # from the right, up the right side
                (1280, 150), # spawn point (right)
                (1100, 155),
                (1040, 200),
                (1050, 300),
                (1000, 375),
                (900, 410),
                (880, 480),
                (890, 560),
                (910, 640),
                (910, 720), # exit point (top, between the shields)
            ],
        ],
        # open ground next to the paths (the sign patches, where the map has them)
        "towerLocations": [
            (420, 390), (620, 320), (580, 600), (800, 630), (210, 550), (100, 360),
            (200, 170), (480, 130), (770, 170), (1080, 410), (1150, 280), (960, 530),
            (970, 460), (730, 460), (910, 320), (630, 250), (730, 610),
        ],
        "enemyWaves": [
            {
                "startTime": 1,
                "phrases": [
                    {"time": 0, "enemyLevels": [3, 3]},
                    {"time": 5, "enemyLevels": [3, 3, 3]},
                    {"time": 10, "enemyLevels": [3, 3, 4, 4]},
                ]
            },
            {
                "startTime": 19,
                "phrases": [
                    {"time": 0, "enemyLevels": [4, 4]},
                    {"time": 5, "enemyLevels": [4, 4, 4]},
                    {"time": 10, "enemyLevels": [4, 5, 5, 5]},
                ]
            },
        ]
    },

    11: {
        # Frozen lakes. Enemies come out of the stone arch (top right) and the
        # pillar (left), and skate round to the exit on the right, by the blue
        # shield.
        "map": "./resources/images/maps/map11.png",
        "paths": [
            [   # from the arch, across the top and down the left lake
                (1085, 650), # spawn point (top right, the arch)
                (1085, 510),
                (900, 510),
                (800, 595),
                (600, 600),
                (500, 540),
                (400, 500),
                (330, 450),
                (330, 330),
                (460, 320),
                (460, 200),
                (470, 110),
                (700, 110),
                (720, 180),
                (800, 220),
                (950, 220),
                (1000, 280),
                (1100, 316),
                (1280, 316), # exit point (right, by the shield)
            ],
            [   # from the pillar
                (160, 320), # spawn point (left, the pillar)
                (330, 325),
                (460, 320),
                (460, 200),
                (470, 110),
                (700, 110),
                (720, 180),
                (800, 220),
                (950, 220),
                (1000, 280),
                (1100, 316),
                (1280, 316), # exit point (right, by the shield)
            ],
        ],
        # open ground next to the paths (the sign patches, where the map has them)
        "towerLocations": [
            (432, 600), (704, 512), (464, 416), (816, 312), (576, 228), (1088, 236),
            (840, 144), (304, 180), (960, 410), (1230, 420), (250, 420), (362, 250),
            (220, 230), (1200, 190),
        ],
        "enemyWaves": [
            {
                "startTime": 1,
                "phrases": [
                    {"time": 0, "enemyLevels": [4, 4]},
                    {"time": 5, "enemyLevels": [4, 4, 4]},
                    {"time": 10, "enemyLevels": [4, 4, 4, 4]},
                ]
            },
            {
                "startTime": 19,
                "phrases": [
                    {"time": 0, "enemyLevels": [4, 4]},
                    {"time": 5, "enemyLevels": [4, 4, 4]},
                    {"time": 10, "enemyLevels": [4, 5, 5, 5]},
                ]
            },
        ]
    },

    12: {
        # A desert road with three ends. Enemies come in at the top and the
        # left, and leave on the right.
        "map": "./resources/images/maps/map12.png",
        "paths": [
            [   # from the top
                (720, 720), # spawn point (top)
                (740, 640),
                (840, 580),
                (910, 520),
                (900, 460),
                (820, 425),
                (600, 415),
                (420, 395),
                (300, 350),
                (270, 290),
                (290, 240),
                (400, 215),
                (560, 225),
                (700, 255),
                (820, 215),
                (950, 180),
                (1150, 175),
                (1280, 175), # exit point (right)
            ],
            [   # from the left
                (0, 340), # spawn point (left)
                (150, 335),
                (270, 300),
                (290, 240),
                (400, 215),
                (560, 225),
                (700, 255),
                (820, 215),
                (950, 180),
                (1150, 175),
                (1280, 175), # exit point (right)
            ],
        ],
        # open ground next to the paths (the sign patches, where the map has them)
        "towerLocations": [
            (620, 160), (50, 430), (1230, 270), (640, 680), (270, 150), (900, 360),
            (380, 470), (730, 490), (450, 280), (90, 240), (1050, 250), (550, 510),
            (1160, 110), (520, 310), (590, 330), (850, 280), (690, 340),
        ],
        "enemyWaves": [
            {
                "startTime": 1,
                "phrases": [
                    {"time": 0, "enemyLevels": [4, 4]},
                    {"time": 5, "enemyLevels": [4, 4, 4]},
                    {"time": 10, "enemyLevels": [4, 4, 4, 4]},
                ]
            },
            {
                "startTime": 19,
                "phrases": [
                    {"time": 0, "enemyLevels": [4, 4]},
                    {"time": 5, "enemyLevels": [4, 4, 4]},
                    {"time": 10, "enemyLevels": [4, 5, 5, 5]},
                ]
            },
        ]
    },

    13: {
        # Enemies come in at the left and the bottom right, and leave at the
        # top between the two blue shields.
        "map": "./resources/images/maps/map13.png",
        "paths": [
            [   # from the left, up the middle
                (0, 170), # spawn point (left)
                (100, 180),
                (150, 250),
                (250, 300),
                (500, 305),
                (680, 320),
                (690, 400),
                (600, 450),
                (300, 455),
                (180, 470),
                (180, 560),
                (300, 610),
                (500, 610),
                (580, 640),
                (580, 720), # exit point (top, between the shields)
            ],
            [   # from the bottom right, up the right side
                (1280, 110), # spawn point (bottom right)
                (1000, 110),
                (850, 150),
                (830, 220),
                (950, 270),
                (1080, 300),
                (1100, 380),
                (1050, 450),
                (800, 455),
                (600, 450),
                (300, 455),
                (180, 470),
                (180, 560),
                (300, 610),
                (500, 610),
                (580, 640),
                (580, 720), # exit point (top, between the shields)
            ],
        ],
        # open ground next to the paths (the sign patches, where the map has them)
        "towerLocations": [
            (600, 530), (850, 530), (1070, 540), (210, 370), (970, 360), (460, 210),
            (720, 240), (170, 110), (50, 260), (100, 620), (1200, 380), (1230, 160),
            (390, 680), (670, 550), (140, 400), (280, 670), (830, 360),
        ],
        "enemyWaves": [
            {
                "startTime": 1,
                "phrases": [
                    {"time": 0, "enemyLevels": [4, 4]},
                    {"time": 5, "enemyLevels": [4, 4, 4]},
                    {"time": 10, "enemyLevels": [4, 4, 5, 5]},
                ]
            },
            {
                "startTime": 19,
                "phrases": [
                    {"time": 0, "enemyLevels": [5, 5]},
                    {"time": 5, "enemyLevels": [5, 5, 5]},
                    {"time": 10, "enemyLevels": [5, 5, 5, 5]},
                ]
            },
        ]
    },

    14: {
        # Two roads come in at the top. They meet, split again round the
        # skeletons, and leave at the bottom and on the right.
        "map": "./resources/images/maps/map14.png",
        "paths": [
            [   # top left road, round the left loop to the bottom
                (450, 720), # spawn point (top left)
                (470, 620),
                (470, 540),
                (330, 515),
                (220, 450),
                (195, 370),
                (240, 300),
                (330, 280),
                (410, 250),
                (425, 160),
                (480, 110),
                (580, 60),
                (620, 0), # exit point (bottom)
            ],
            [   # top right road, round the right loop
                (845, 720), # spawn point (top right)
                (830, 620),
                (800, 540),
                (900, 510),
                (1100, 505),
                (1180, 470),
                (1185, 380),
                (1150, 290),
                (1100, 200),
                (1110, 140),
                (1200, 115),
                (1280, 110), # exit point (right)
            ],
            [   # top left road, across and round the right loop
                (450, 720), # spawn point (top left)
                (470, 620),
                (470, 540),
                (560, 515),
                (800, 510),
                (1100, 505),
                (1180, 470),
                (1185, 380),
                (1150, 290),
                (1100, 200),
                (1110, 140),
                (1200, 115),
                (1280, 110), # exit point (right)
            ],
            [   # top right road, down the middle to the bottom
                (845, 720), # spawn point (top right)
                (830, 620),
                (790, 520),
                (760, 460),
                (700, 400),
                (640, 350),
                (560, 310),
                (450, 280),
                (410, 250),
                (425, 160),
                (480, 110),
                (580, 60),
                (620, 0), # exit point (bottom)
            ],
        ],
        # open ground next to the paths (the sign patches, where the map has them)
        "towerLocations": [
            (580, 430), (1230, 170), (1030, 600), (140, 510), (230, 200), (740, 680),
            (380, 680), (1010, 240), (350, 420), (1230, 520), (900, 420), (1070, 410),
            (630, 580), (470, 350), (590, 210), (370, 350), (700, 600), (1000, 400),
        ],
        "enemyWaves": [
            {
                "startTime": 1,
                "phrases": [
                    {"time": 0, "enemyLevels": [4, 4]},
                    {"time": 5, "enemyLevels": [4, 4, 4]},
                    {"time": 10, "enemyLevels": [4, 4, 5, 5]},
                ]
            },
            {
                "startTime": 19,
                "phrases": [
                    {"time": 0, "enemyLevels": [5, 5]},
                    {"time": 5, "enemyLevels": [5, 5, 5]},
                    {"time": 10, "enemyLevels": [5, 5, 5, 5]},
                ]
            },
        ]
    },

    15: {
        # The same place as level 14, drawn differently. The right-hand road
        # ends at the blue portal at the bottom.
        "map": "./resources/images/maps/map15.png",
        "paths": [
            [   # top left road, round the left loop to the bottom
                (365, 720), # spawn point (top left)
                (365, 600),
                (320, 525),
                (240, 490),
                (204, 456),
                (200, 408),
                (210, 360),
                (250, 325),
                (340, 305),
                (420, 290),
                (440, 250),
                (430, 180),
                (410, 120),
                (385, 60),
                (370, 0), # exit point (bottom)
            ],
            [   # top right road, round the right loop to the portal
                (835, 720), # spawn point (top right)
                (835, 600),
                (860, 520),
                (1000, 515),
                (1150, 505),
                (1175, 440),
                (1195, 376),
                (1164, 312),
                (1116, 264),
                (1026, 216),
                (942, 184),
                (880, 150),
                (878, 110), # exit point (the blue portal)
            ],
            [   # top left road, across and round the right loop to the portal
                (365, 720), # spawn point (top left)
                (365, 600),
                (400, 520),
                (600, 515),
                (860, 515),
                (1000, 515),
                (1150, 505),
                (1175, 440),
                (1195, 376),
                (1164, 312),
                (1116, 264),
                (1026, 216),
                (942, 184),
                (880, 150),
                (878, 110), # exit point (the blue portal)
            ],
            [   # top right road, down the middle to the bottom
                (835, 720), # spawn point (top right)
                (835, 600),
                (800, 520),
                (760, 480),
                (720, 420),
                (680, 380),
                (620, 345),
                (540, 315),
                (460, 295),
                (440, 250),
                (430, 180),
                (410, 120),
                (385, 60),
                (370, 0), # exit point (bottom)
            ],
        ],
        # the tower platforms drawn on the map
        "towerLocations": [
            (245, 630), (505, 600), (690, 600), (960, 645), (1160, 565), (85, 420),
            (350, 370), (520, 365), (1055, 340), (795, 200), (265, 110), (530, 130),
            (1020, 90), (340, 200), (850, 430), (380, 440), (420, 370), (960, 270),
            (600, 420), (1080, 160),
        ],
        "enemyWaves": [
            {
                "startTime": 1,
                "phrases": [
                    {"time": 0, "enemyLevels": [4, 4]},
                    {"time": 5, "enemyLevels": [4, 4, 4]},
                    {"time": 10, "enemyLevels": [4, 4, 4, 4]},
                ]
            },
            {
                "startTime": 19,
                "phrases": [
                    {"time": 0, "enemyLevels": [4, 4]},
                    {"time": 5, "enemyLevels": [4, 4, 4]},
                    {"time": 10, "enemyLevels": [4, 5, 5, 5]},
                ]
            },
            {
                "startTime": 37,
                "phrases": [
                    {"time": 0, "enemyLevels": [5, 5]},
                    {"time": 5, "enemyLevels": [5, 5, 5]},
                    {"time": 10, "enemyLevels": [5, 5, 5, 5]},
                ]
            },
        ]
    },
}

# The tower bar: a row of square tiles along the bottom of the screen, one for
# each tower type. Adding a type to TowerType adds a tile for it here too.
TILE_WIDTH = 84
TILE_GAP = 12
TILE_ICON_HEIGHT = 50

def make_tower_tiles():
    """Return a {tower type: rectangle} dictionary, with the row of tiles centered."""
    count = len(TowerType)
    bar_width = count * TILE_WIDTH + (count - 1) * TILE_GAP
    left = (SCREEN_WIDTH - bar_width) / 2
    return {
        tower_type: arcade.LBWH(left + i * (TILE_WIDTH + TILE_GAP), TILE_GAP, TILE_WIDTH, TILE_WIDTH)
        for i, tower_type in enumerate(TowerType)
    }

TOWER_TILES = make_tower_tiles()

# The button shown in the middle of the screen when the game ends
RESTART_BUTTON = arcade.XYWH(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - 80, 240, 60)

class TowerDefenseGame(arcade.Window):
    """
    Main application class.

    NOTE: Go ahead and delete the methods you don't need.
    If you do need a method, delete the 'pass' and replace it
    with your own code. Don't leave 'pass' in this program.
    """
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
        self.background_textures = []

        # game state variables (reset() sets the starting values)
        self.gold = 0
        self.lives = 0  # lose one each time an enemy makes it to the exit
        self.game_over = False  # True once the game ends, whether you won or lost
        self.won = False  # True if the game ended because you beat the last level
        self.mouse_x, self.mouse_y = 0, 0
        self.selected_tower_type = TowerType.BASIC
        self.dragging = False
        self.current_level = 1

        # If you have sprite lists, you should create them here,
        # and set them to None
        self.enemy_list = arcade.SpriteList()
        self.tower_list = arcade.SpriteList()
        self.projectile_list = []

        #self.enemy_path = [(0, 360), (1280, 360)]  # walk straight across the middle of the screen
        # These are filled in by load_level(), which reset() calls
        self.enemy_paths = []  # every path enemies can take on this map
        self.path_weights = None  # how likely each path is (None = all the same)
        self.tower_locations = []
        self.spawn_schedule = []  # (spawn time, enemy level) for every enemy still to come
        self.game_time = 0.0  # seconds since the current level started

        self.enemy_spacing = 0.75  # seconds between enemies in the same phrase, so they don't stack
        self.tower_spot_size = 0  # set in setup() to match the tower's width
        self.occupied_spots = set()  # tower locations that already have a tower
        self.tower_icon = None  # picture for the tower bar, set in setup()

    def setup(self):
        self.reset()

        # We start with no towers. Tower spots are squares as wide as a tower,
        # marking where its base goes, so measure a sample tower for the size.
        sample_tower = Tower(0, 0)
        self.tower_spot_size = sample_tower.width

        # The tower image has a lot of empty space around it, so cut that off
        # to get a picture that fills the tiles in the tower bar.
        left, top, right, bottom = sample_tower.texture.image.getbbox()
        self.tower_icon = sample_tower.texture.crop(left, top, right - left, bottom - top)

        # Create an enemy

        # enemy = Enemy(self.enemy_path, level=self.enemy_level)
        # self.enemy_list.append(enemy)

    def reset(self):
        """Start a new game from level 1. Used at launch and by the restart button."""
        self.gold = 100
        self.lives = 20
        self.game_over = False
        self.won = False
        self.selected_tower_type = TowerType.BASIC

        self.enemy_list.clear()
        self.tower_list.clear()
        self.projectile_list.clear()
        self.occupied_spots.clear()

        self.load_level(1)

    def sell_all_towers(self):
        """Remove every tower and give back what it cost."""
        for tower in self.tower_list:
            self.gold += tower.tower_type.value.cost
        self.tower_list.clear()
        self.occupied_spots.clear()
        self.projectile_list.clear()

    def load_level(self, level_number):
        """Point the map, enemy path, tower spots and enemy waves at the given level."""
        level_data = levels[level_number]
        self.current_level = level_number

        self.background_textures = [arcade.load_texture(level_data["map"])]
        self.enemy_paths = level_data["paths"]
        self.path_weights = level_data.get("pathWeights")  # None means every path is equally likely
        self.tower_locations = level_data["towerLocations"]

        # Each level has its own map, so the old towers would be standing in
        # the wrong places. Take them down and refund them so you can rebuild.
        self.sell_all_towers()

        # Wave start times count from the start of the level, so restart the clock
        self.game_time = 0.0

        # Enemy waves: build a list of (spawn time, enemy level) for every enemy
        # in every wave, sorted so the next enemy to spawn is always first.
        self.spawn_schedule = []
        for wave in level_data["enemyWaves"]:
            for phrase in wave["phrases"]:
                phrase_time = wave["startTime"] + phrase["time"]

                for i, enemy_level in enumerate(phrase["enemyLevels"]):
                    self.spawn_schedule.append((phrase_time + i * self.enemy_spacing, enemy_level))

        self.spawn_schedule.sort()

    def level_ended(self):
        """True once every enemy has spawned and none are left on the map."""
        return not self.spawn_schedule and not self.enemy_list

    def advance_level(self):
        """Move on to the next level, or end the game after the last one."""
        if self.current_level >= len(levels):
            self.game_over = True
            self.won = True
            return

        self.load_level(self.current_level + 1)
        print(f"Now on level {self.current_level}")

    def on_update(self, delta_time):
            """
            All the logic to move, and the game logic goes here.
            Normally, you'll call update() on the sprite lists that
            need it.
            """
            if self.game_over:
                return

            if self.level_ended():
                self.advance_level()
                if self.game_over:
                    return

            ## Add enemies
            self.enemy_list.update()
            self.game_time += delta_time
            # spawn every enemy whose time has come
            while self.spawn_schedule and self.spawn_schedule[0][0] <= self.game_time:
                _, level = self.spawn_schedule.pop(0)
                path = random.choices(self.enemy_paths, weights=self.path_weights)[0]
                self.enemy_list.append(Enemy(path, level=level))

            # enemies that make it to the exit cost us a life
            for enemy in list(self.enemy_list):
                if enemy.reached_end:
                    enemy.remove_from_sprite_lists()
                    self.lives -= 1
            
            if self.lives <= 0:
                self.lives = 0
                self.game_over = True

            for tower in self.tower_list:
                tower.on_update(delta_time, self.enemy_list, self.projectile_list)

            for projectile in self.projectile_list:
                projectile.update(delta_time)
                self.gold += projectile.gold_reward
            self.projectile_list = [p for p in self.projectile_list if p.alive]

    def on_draw(self):
        """
        Render the screen.
        """
        # This command should happen before we start drawing. It will clear
        # the screen to the background color, and erase what we drew last frame.
        self.clear()

        for i, texture in enumerate(self.background_textures):
            arcade.draw_texture_rect(
                texture = texture,
                rect = arcade.LBWH(i * SCREEN_WIDTH, 0, SCREEN_WIDTH, SCREEN_HEIGHT)
            )

        # Draw a gray box on every empty spot where a tower can be placed
        for x, y in self.tower_locations:
            if (x, y) in self.occupied_spots:
                continue

            spot = arcade.XYWH(x, y, self.tower_spot_size, self.tower_spot_size)
            arcade.draw_rect_filled(spot, (128, 128, 128, 160))
            arcade.draw_rect_outline(spot, arcade.color.DARK_GRAY, 2)

        self.tower_list.draw()
        self.enemy_list.draw()
        
        for projectile in self.projectile_list:
            projectile.draw()
        
        for enemy in self.enemy_list:
            enemy.draw_health_bar()

        # Draw UI text
        arcade.draw_text(f"Level: {self.current_level}", 10, 620, arcade.color.BLACK, 20)
        arcade.draw_text(f"Lives: {self.lives}", 10, 590, arcade.color.BLACK, 20)
        arcade.draw_text(f"Gold: {self.gold}", 10, 560, arcade.color.BLACK, 20)

        # Draw ghost tower on mouse hover, with the selected tower's range around it
        # (but not over the tower bar, where you're picking a tower, not placing one)
        if self.find_tower_tile(self.mouse_x, self.mouse_y) is None:
            selected = self.selected_tower_type.value
            arcade.draw_circle_filled(self.mouse_x, self.mouse_y, 20, (0, 0, 255, 100))
            arcade.draw_circle_outline(self.mouse_x, self.mouse_y, selected.range, (0, 0, 255, 100), 2)

        self.draw_tower_bar()

        if self.game_over:
            arcade.draw_text(
                "YOU WIN!" if self.won else "GAME OVER",
                SCREEN_WIDTH / 2,
                SCREEN_HEIGHT / 2,
                arcade.color.GOLD if self.won else arcade.color.RED,
                64,
                anchor_x="center",
                anchor_y="center",
                bold=True,
            )

            # Restart button, lighter while the mouse is over it
            hovering = RESTART_BUTTON.point_in_rect((self.mouse_x, self.mouse_y))
            button_color = arcade.color.GRAY if hovering else arcade.color.DARK_SLATE_GRAY
            arcade.draw_rect_filled(RESTART_BUTTON, button_color)
            arcade.draw_rect_outline(RESTART_BUTTON, arcade.color.WHITE, 3)
            arcade.draw_text(
                "Play Again",
                RESTART_BUTTON.x,
                RESTART_BUTTON.y,
                arcade.color.WHITE,
                24,
                anchor_x="center",
                anchor_y="center",
            )

    def draw_tower_bar(self):
        """Draw a tile for each tower type, with the selected one lit up."""
        for number, (tower_type, tile) in enumerate(TOWER_TILES.items(), start=1):
            stats = tower_type.value

            if tower_type == self.selected_tower_type:
                tile_color, text_color, too_expensive_color = (255, 255, 255, 215), arcade.color.BLACK, arcade.color.RED
            else:
                tile_color, text_color, too_expensive_color = (0, 0, 0, 190), arcade.color.WHITE, (255, 130, 130)

            # The label turns red when you can't afford the tower
            label_color = text_color if self.gold >= stats.cost else too_expensive_color

            arcade.draw_rect_filled(tile, tile_color)

            icon_width = TILE_ICON_HEIGHT * self.tower_icon.width / self.tower_icon.height
            icon = arcade.XYWH(tile.x, tile.y + 9, icon_width, TILE_ICON_HEIGHT)
            arcade.draw_texture_rect(self.tower_icon, icon, color=stats.color)

            # The number key that selects this tower
            arcade.draw_text(
                str(number), tile.left + 7, tile.top - 7, text_color, 14, anchor_y="top", bold=True
            )
            arcade.draw_text(
                f"{stats.name} ${stats.cost}", tile.x, tile.bottom + 6, label_color, 10, anchor_x="center"
            )

    def select_tower(self, tower_type):
        """Choose which tower type the next click on a tower spot will build."""
        self.selected_tower_type = tower_type
        print(f"selected {tower_type.value.name} Tower")

    # --- Keyboard Events ---
    def on_key_press(self, symbol: int, modifiers: int):
        """
        Called whenever a key on the keyboard is pressed.

        For a full list of keys, see:
        https://api.arcade.academy/en/latest/arcade.key.html
        """
        if symbol in TOWER_KEYS:
            tower_types = list(TowerType)
            index = TOWER_KEYS.index(symbol)
            if index < len(tower_types):
                self.select_tower(tower_types[index])
        elif symbol == arcade.key.ESCAPE:
            self.close()
    
    def on_key_release(self, symbol: int, modifiers: int):
        """
        Called whenever the user lets off a previously pressed key.
        """
        if symbol in TOWER_KEYS:
            print("Tower selection key released.")

    # --- Mouse Motion Events ---
    def on_mouse_motion(self, x: float, y: float, dx: float, dy: float):
        """
        Called whenever the mouse moves.
        """
        self.mouse_x, self.mouse_y = x, y

    def on_mouse_press(self, x: float, y: float, button: int, key_modifiers: int):
        """
        Called when the user presses a mouse button.
        """
        if self.game_over:
            # The game has ended, so the restart button is the only thing to click
            if button == arcade.MOUSE_BUTTON_LEFT and RESTART_BUTTON.point_in_rect((x, y)):
                self.reset()
            return

        if button == arcade.MOUSE_BUTTON_LEFT:
            # Clicking a tile in the tower bar selects that tower type
            clicked_type = self.find_tower_tile(x, y)
            if clicked_type is not None:
                self.select_tower(clicked_type)
                return

            # Spend gold & place a tower, but only on an empty tower spot
            spot = self.find_tower_spot(x, y)
            if spot is None:
                return
            
            tower_cost = self.selected_tower_type.value.cost
            if self.gold < tower_cost:
                print(f"Not enough gold to place a {self.selected_tower_type.value.name} Tower.")
                return
            
            self.place_tower(spot, self.selected_tower_type)
            self.gold -= tower_cost
            print(f"Placed {self.selected_tower_type.value.name} Tower at {spot}")
        elif button == arcade.MOUSE_BUTTON_RIGHT:
            self.dragging = True
            print("Started right-click drag mode.")

    def find_tower_tile(self, x, y):
        """Return the tower type whose tile is under (x, y), or None if there isn't one."""
        for tower_type, tile in TOWER_TILES.items():
            if tile.point_in_rect((x, y)):
                return tower_type
        return None

    def find_tower_spot(self, x, y):
        """Return the empty tower spot under (x, y), or None if there isn't one."""
        half = self.tower_spot_size / 2
        for spot_x, spot_y in self.tower_locations:
            if (spot_x, spot_y) in self.occupied_spots:
                continue
            
            if abs(x - spot_x) <= half and abs(y - spot_y) <= half:
                return (spot_x, spot_y)
        return None

    def place_tower(self, spot, tower_type: TowerType = TowerType.BASIC):
        """Build a tower of the given type standing on the given spot."""
        spot_x, spot_y = spot
        tower = Tower(spot_x, spot_y, tower_type)

        # The tower image has empty space under it, so line up the bottom of
        # the visible tower with the bottom of the gray square.
        image = tower.texture.image
        base_offset = (image.getbbox()[3] - image.height / 2) * tower.scale_y
        tower.center_y = spot_y - self.tower_spot_size / 2 + base_offset

        self.tower_list.append(tower)
        self.occupied_spots.add(spot)

    def on_mouse_release(self, x: float, y: float, button: int, key_modifiers: int):
        """
        Called when a user releases a mouse button.
        """
        if button == arcade.MOUSE_BUTTON_RIGHT:
            self.dragging = False
            print("Ended right-click drag mode.")
    
    def on_mouse_drag(self, x: float, y: float, dx: float, dy: float, buttons: int, modifiers: int):
        """Called when the user drags the mouse."""
        self.mouse_x, self.mouse_y = x, y
        if self.dragging:
            # Dragging to pan map or remove towers
            pass
    
    def on_mouse_scroll(self, x: float, y: float, scroll_x: float, scroll_y: float):
        """Called when the user scrolls the mouse wheel."""
        if scroll_y > 0:
            print("Zoom in or cycle forward.")
        else:
            print("Zoom in or cycle forward.")