# Trim video from desired length

import moviepy.editor as mpe

def main():
    video = input("Video to trim >>> ")
    start = input("Start time (in seconds) >>> ")
    end = input("End time (in seconds) >>> ")
    n_video = input("Name of new video (with extension; ex: file.mp4)>>> ")

    clip = mpe.VideoFileClip(video).subclip(int(start), int(end))
    clip.write_videofile(n_video)
    print("Done!")


if __name__ == "__main__":
    main()

