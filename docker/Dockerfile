# Use an official Python runtime as a parent image
FROM python:2.7-slim-buster

# Set one or more individual labels
LABEL maintainer="Ramon Bartl"
LABEL email="rb@ridingbytes.com"
LABEL senaite.core.version="ad7f240ea35ba69a16e194f79af0ac4d898c582f"

# Set environment variables
ENV SENAITE_HOME=/home/senaite \
    SENAITE_USER=senaite \
    SENAITE_INSTANCE_HOME=/home/senaite/senaitelims \
    SENAITE_DATA=/data \
    SENAITE_FILESTORAGE=/data/filestorage \
    SENAITE_BLOBSTORAGE=/data/blobstorage

# Create the senaite user
RUN useradd --system -m -d $SENAITE_HOME -U -u 500 $SENAITE_USER

# Create directories
RUN mkdir -p $SENAITE_INSTANCE_HOME $SENAITE_FILESTORAGE $SENAITE_BLOBSTORAGE

COPY docker/build_deps.txt docker/run_deps.txt docker/docker-initialize.py docker/docker-entrypoint.sh docker/docker-buildout.sh /
COPY docker/requirements.txt $SENAITE_INSTANCE_HOME/
RUN sed -i 's|http://deb.debian.org/debian|https://archive.debian.org/debian|g' /etc/apt/sources.list && \
    sed -i 's|http://security.debian.org/debian-security|https://archive.debian.org/debian-security|g' /etc/apt/sources.list && \
    apt-get update \
    # Install system packages
    && apt-get install -y --no-install-recommends $(grep -vE "^\s*#" /build_deps.txt | tr "\n" " ") \
    && apt-get install -y --no-install-recommends $(grep -vE "^\s*#" /run_deps.txt | tr "\n" " ") \
    && pip install -r $SENAITE_INSTANCE_HOME/requirements.txt

WORKDIR $SENAITE_INSTANCE_HOME
COPY buildout.cfg release.cfg setup.py setup.cfg README.rst CONTRIBUTORS.rst CHANGES.rst ./
COPY src/bika/ src/bika/
RUN /docker-buildout.sh -c release.cfg \
    && chown -R senaite:senaite $SENAITE_HOME $SENAITE_DATA \
    # Cleanup
    && apt-get purge -y --auto-remove $(grep -vE "^\s*#" /build_deps.txt  | tr "\n" " ") \
    && rm -rf /$SENAITE_HOME/buildout-cache \
    && rm -rf /var/lib/apt/lists/*


# Mount external volume
VOLUME /data

# Expose instance port
EXPOSE 8080

ENTRYPOINT ["/docker-entrypoint.sh"]
CMD ["start"]
