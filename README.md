# RevilToolSet-AutoBatch

This Python script automates the conversion of .mod and .lmt files into .glb format using the RevilToolset command-line utilities.
Normally, you would have to convert the .mod->.glb, then create a batch.json which includes a nested list of your converted .glb as well as any .lmt files that you wish to pair with the model, and run the .lmt->.glb. This cuts out the middleman entirely.

For the script to work, you just have to place it in the RevilToolSet root (where the .cmd files are located), and you can drag-and-drop files/a folder onto the python script. It will output the finished .glb (appended with _OUT) inside of the input folder.
To keep the system clean, I would recommend having some sort of "Input" folder inside of RevilToolSet.

This can also be run CLI-wise, if you feel like doing that.

## Requirements
- Python 3.8+
- RevilToolSet

## TODO
- Integrate Kuriimu2 for unpacking, removing another middleman
- GUI (for simplicity's sake)
