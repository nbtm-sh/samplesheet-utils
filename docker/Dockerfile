FROM python:3.9-slim

LABEL authors="nbtm-sh @ unsw.edu.au" \
	title="nbtm-sh/samplesheet-utils" \
	Version="1.3.4" \
	description="Dockerfile containing samplesheetutils"

RUN apt-get update && \
	apt-get install -y --no-install-recommends \
	build-essential \
	procps

RUN pip install samplesheetutils==1.3.4
