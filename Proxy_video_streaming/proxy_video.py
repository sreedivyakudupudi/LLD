from video import Video
from real_video import RealVideo

class ProxyVideo(Video):
     def __init__(self, filename, user_role):
         self.filename = filename
         self.user_role = user_role
         self.video = None

     def _get_real_video(self):
         if self.video is None:
             self.video = RealVideo(self.filename)
         return self.video

     def playback(self):
         if self.user_role != "premium":
             print("Access denied: Please upgrade to premium to play this video.")
             return
         real_video = self._get_real_video()
         print("Proxy: Checking access before playing the video.")
         real_video.playback()