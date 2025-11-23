# Smart Smile Selfie Snapper 📸

A Python project that uses Computer Vision to detect faces and smiles in real-time. When a smile is detected, the program automatically captures a selfie!

## Key Features (Modified Version)
* **ROI Logic Optimization:** Unlike standard detectors that scan the whole screen, this version isolates the face first (Region of Interest) to drastically reduce false positives and improve performance.
* **Auto-Capture:** Automatically saves a `.png` snapshot when a smile is detected.
* **Spam Prevention:** Includes a cooldown timer so it doesn't take 100 photos in one second.
* **Visual Interface:** Custom Green (Face) and Yellow (Smile) indicators with status text.

## Requirements
1.  Python 3.x
2.  OpenCV (`opencv-python`)

## How to Run
1.  Install the library:
    ```sh
    pip install opencv-python
    ```
2.  Ensure `haarcascade_frontalface_default.xml` and `haarcascade_smile.xml` are in the same folder.
3.  Run the script:
    ```sh
    python main.py
    ```

## License
This project is based on the work of Insanecodes and is distributed under the MIT License.