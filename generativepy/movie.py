# Author:  Martin McBride
# Created: 2019-01-24
# Copyright (C) 2018, Martin McBride
# License: MIT
"""
The movie consists of a sequence of frames, where each frame is a NumPy array. Movies are
generated and processed using a lazy iterators tht generates frames on demand.

The movie module provides functionality to create video clips (or "scenes"), incorporate audio files, and compile separate scenes
into complete movies.
"""

import numpy as np
from PIL import Image
from generativepy.utils import temp_file
from moviepy.audio.io.AudioFileClip import AudioFileClip
from moviepy.video.VideoClip import VideoClip
from moviepy.video.compositing.CompositeVideoClip import concatenate_videoclips
import subprocess as sp
import pathlib
import logging
import time


def normalise_array(array):
    """
    If greyscale array has a shape [a, b, 1] it must be normalised to [a, b] otherwise
    the pillow fromarray function will give an error.

    This function first checks if normalisation is necessary, and then creates a new normalised array if
    required.

    Args:
        array: numpy array - the image data as a numpy array.

    Returns:
        Normalised array. This will either be a new array (if normalisation was required) or the original array (if
        no normalisation was required).

    """
    if array.ndim == 3 and array.shape[2] == 1:
        return np.squeeze(array, axis=2)
    return array

def duplicate_frame(frame, count):
    """
    Duplicate a single frame, multiple times.

    Args:
        frame: numpy array - the frame
        count: int - Number of times to duplicate

    Returns:
        A generator object.
    """
    pass

def save_frame(outfile, frame):
    """
    Save a frame as a png image

    Args:
        outfile: str - full name and path of the file (.png extension optional)
        frame: numpy array - the frame
    """

    if outfile.lower().endswith('.png'):
        outfile = outfile[:-4]
    image = Image.fromarray(normalise_array(frame))
    image.save(outfile + '.png')

def save_frames(outfile, frames):
    """
    Save a sequence of frame as a sequence of png images

    Args:
        outfile: str - base name and path of the file (.png extension optional).
        frames: numpy arrays - the sequence of frames.
    """

    if outfile.lower().endswith('.png'):
        outfile = outfile[:-4]
    for i, frame in enumerate(frames):
        image = Image.fromarray(normalise_array(frame))
        image.save(outfile + str(i).zfill(8) + '.png')


def create_videoclip(frames, duration, frame_rate, audio_in=None):
    """
    Create a VideoClip object from a sequence of frames and an optional audio file.
    Args:
        frames: numpy arrays - the sequence of frames.
        duration: number - duration of clip in seconds.
        frame_rate: number - frame rate, frames per second.
        audio_in: str - file name of audio file, or None.

    Returns:
        A `VideoClip` object.
    """
    pass


class MovieBuilder():
    """
    Builds up a movie from a set of clips.
    """

    def __init__(self, frame_rate):
        """
        Args:
            frame_rate: number - frame rate, frames per second.
        """
        self.frame_rate = frame_rate
        self.frame_sources = []
        self.audio_files = []
        self.duration = []

    def add_scene(self, frame_source_duration, audio_file=None):
        """
        Add a scene (a sequence of frame plus an optional audio file).

        Note, due to the requirements of the MoviePy library, if the movie has sound then every scene must include a sound file (use
        a slient file if no sound is required for a particular scene). Alternatively, if the movie has no sound,then don;t include
        a sound file with any of the scenes.

        Also note that the sound file should be at least as long as the video duration.

        Args:
            frame_source_duration: tuple - frame_source, duration. frame_source is a iterator returning
                numpy frame objects, duration is the clip duration in seconds
            audio_file: str - name of MP3 file, or None.

        Returns:

        """
        pass

    def make_movie(self, video_out, source=None):
        """
        Make a movie of either all the clips that have been added, or just a single clip if source is not None.

        Args:
            video_out: str - Filename of output file.
            source: int - set to index of a clip to use just that clip, or None to join all clips.
        """
        pass
