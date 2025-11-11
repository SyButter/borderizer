# Image Border App

This is a desktop application that allows you to add a white border to an image after centering and cropping it to a selected aspect ratio.

## Prerequisites

1.  **Install Python:** Make sure you have Python 3 installed on your system. You can download it from [python.org](https://python.org).
2.  **Download the Code:** You should have the `image_border_app` directory on your computer.

## Setup and Testing

1.  **Open a Terminal:** Open a terminal or command prompt.

2.  **Navigate to the Project Directory:** Use the `cd` command to go into the project directory:
    ```bash
    cd path/to/image_border_app
    ```

3.  **Create a Virtual Environment:**
    ```bash
    python3 -m venv venv
    ```

4.  **Activate the Virtual Environment:**
    *   On **Windows**:
        ```bash
        venv\Scripts\activate
        ```
    *   On **macOS and Linux**:
        ```bash
        source venv/bin/activate
        ```

5.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

6.  **Run the Application:**
    ```bash
    python3 main.py
    ```
    The application window should now appear, and you can test its functionality.

## Packaging the Application (Creating an `.exe` or macOS app)

1.  **Install PyInstaller:** If you haven't already, install PyInstaller in your activated virtual environment:
    ```bash
    pip install pyinstaller
    ```

2.  **Run PyInstaller:**
    *   Navigate to the `image_border_app` directory in your terminal if you aren't already there.
    *   Run the following command:
        ```bash
        pyinstaller --onefile --windowed --name ImageBorderApp main.py
        ```
    *   `--onefile`: This bundles everything into a single executable.
    *   `--windowed`: This prevents a console window from appearing when you run the application.
    *   `--name ImageBorderApp`: This sets the name of your final application.

3.  **Find the Executable:**
    *   PyInstaller will create a `dist` directory inside your `image_border_app` folder.
    *   Inside the `dist` directory, you will find:
        *   `ImageBorderApp.exe` on **Windows**.
        *   An `ImageBorderApp.app` bundle on **macOS**.

You can now distribute this executable file or application bundle. To create a `.dmg` file on macOS for easier distribution, you would typically use other tools like `hdiutil` to package the `.app` bundle.
