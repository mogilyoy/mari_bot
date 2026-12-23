FROM python:3.12.4

COPY . .
WORKDIR .

COPY requirements.txt ./
RUN pip install -r requirements.txt

CMD [ "python", "main.py" ]