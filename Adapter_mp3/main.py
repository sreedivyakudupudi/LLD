from Mp4player import Mp4player
from VlcPlayer import VlcPlayer
from AviPlayer import AviPlayer

from Mp4Adapter import Mp4Adapter
from VLCAdapter import VLCAdapter
from AviAdapter import AviAdapter

from AudioPlayer import AudioPlayer


def main():

    mp4_adapter = Mp4Adapter(Mp4player())
    vlc_adapter = VLCAdapter(VlcPlayer())
    avi_adapter = AviAdapter(AviPlayer())

    # Client works with the common interface
    print("----------------")
    player = AudioPlayer(mp4_adapter)

    player.play("movie.mp4")
    player.pause()
    player.stop()

    print("----------------")

    player = AudioPlayer(vlc_adapter)

    player.play("video.vlc")
    player.pause()
    player.stop()

    print("------------------")

    player = AudioPlayer(avi_adapter)

    player.play("sample.avi")
    player.pause()
    player.stop()


if __name__ == "__main__":
    main()