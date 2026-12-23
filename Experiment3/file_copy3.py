import os

source = None
destination = None
success = True

try:
    # Open source file
    source = os.open("source.txt", os.O_RDONLY)

    # Open destination file
    destination = os.open(
        "destination.txt",
        os.O_WRONLY | os.O_CREAT | os.O_TRUNC,
        0o644
    )

    while True:
        # Read data from source file
        data = os.read(source, 1024)

        if not data:
            break

        # Write data to destination file
        while data:
            written = os.write(destination, data)

            if written == 0:
                raise OSError("Unable to write data")

            data = data[written:]

except OSError as error:
    print("Error:", error)
    success = False

finally:
    # Close source file
    if source is not None:
        try:
            os.close(source)
        except OSError as error:
            print("Source close error:", error)
            success = False

    # Close destination file
    if destination is not None:
        try:
            os.close(destination)
        except OSError as error:
            print("Destination close error:", error)
            success = False

if success:
    print("File data copied successfully")