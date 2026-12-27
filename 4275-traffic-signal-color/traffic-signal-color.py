class Solution(object):
    def trafficSignal(self, timer):
        signal = ["Green", "Orange", "Red", "Invalid"]
        if timer == 0:
            return signal[0]
        elif timer == 30:
            return signal[1]
        elif 30 < timer <= 90:
            return signal[2]
        else:
            return signal[3]