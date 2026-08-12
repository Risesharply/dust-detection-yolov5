
import numpy as np
from Tracker import Tracker


class TSYDD(object):
    def __init__(self, max_age=15, n_init=3):

        # tracker maintain a list contains(self.tracks) for each Track object
        self.tracker = Tracker(max_age=max_age, n_init=n_init)

    def update(self, detections):
        #print('dets:', detections)
        # update tracker ********************************************************************************************
        self.tracker.predict()  # predict based on t-1 info
        # for first frame, this function do nothing

        # detections is the measurement results as time T
        remove_indices = self.tracker.update(detections)
        return remove_indices
    def re_temp(self):
        re = self.tracker.re_temp()
        return re

    def clear_tracker(self):
        self.tracker.clear()





