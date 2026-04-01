from setuptools import setup

setup(
    name="discord-attachments-downloader",
    version="1.6.0",
    description="A program which automatically downloads the attachments of Discord messages from a Discord data package.",
    py_modules=["discord-attachments-downloader"],
    entry_points={
        "console_scripts": ["discord-attachments-downloader=discord_attachments_downloader:main"],
    },
)