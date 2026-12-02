FROM python:3.11-slim
LABEL MAINTAINER="Edson Manuel Solorzano Belisario"
ENV PS1="\[\e[0;33m\]|> eco <| \[\e[1;35m\]\W\[\e[0m\] \[\e[0m\]# "

WORKDIR /src
COPY . /src
RUN pip install --no-cache-dir .
WORKDIR /
ENTRYPOINT ["eco"]
