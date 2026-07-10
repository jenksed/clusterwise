FROM python:3.13-alpine

WORKDIR /opt/field-notes
COPY app.py dependency.py worker.py job.py ./
RUN addgroup -S fieldnotes && adduser -S -G fieldnotes -u 10001 fieldnotes \
    && mkdir -p /data && chown -R fieldnotes:fieldnotes /data /opt/field-notes
USER 10001:10001
EXPOSE 18765 18766
ENTRYPOINT ["python3"]
CMD ["app.py", "--host", "0.0.0.0", "--data-dir", "/data"]
