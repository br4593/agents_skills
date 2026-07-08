#include "circular_buffer.h"

void CircularBufferInit(circular_buffer_t *buffer, uint8_t *storage, size_t capacity)
{
    buffer->data = storage;
    buffer->capacity = capacity;
    buffer->head = 0u;
    buffer->tail = 0u;
}

bool CircularBufferPush(circular_buffer_t *buffer, uint8_t value)
{
    size_t next = (buffer->head + 1u) % buffer->capacity;
    if (next == buffer->tail) {
        return false;
    }

    buffer->data[buffer->head] = value;
    buffer->head = next;
    return true;
}

bool CircularBufferPop(circular_buffer_t *buffer, uint8_t *value)
{
    if (buffer->tail == buffer->head) {
        return false;
    }

    *value = buffer->data[buffer->tail];
    buffer->tail = (buffer->tail + 1u) % buffer->capacity;
    return true;
}

size_t CircularBufferCount(const circular_buffer_t *buffer)
{
    if (buffer->head >= buffer->tail) {
        return buffer->head - buffer->tail;
    }
    return buffer->capacity - buffer->tail + buffer->head;
}
