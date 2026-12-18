#ifndef MESSAGING_H
#define MESSAGING_H

#include <rabbitmq-c/amqp.h>

void publicar_resultado(amqp_connection_state_t conn,const char * json);

char *crear_json(int id, float resultado);

#endif // MESSAGING_H