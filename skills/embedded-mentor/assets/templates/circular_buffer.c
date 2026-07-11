#include "circular_buffer.h"

bool CircularBufferInit(circular_buffer_t *buffer, uint8_t *storage, size_t capacity)
{
    if (buffer == NULL || storage == NULL || capacity < 2u) {
        return false;
    }

    buffer->data = storage;
    buffer->capacity = capacity;
    buffer->head = 0u;
    buffer->tail = 0u;
    return true;
}

bool CircularBufferPush(circular_buffer_t *buffer, uint8_t value)
{
    if (buffer == NULL || buffer->data == NULL || buffer->capacity < 2u) {
        return false;
    }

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
    if (buffer == NULL || value == NULL || buffer->data == NULL || buffer->capacity < 2u) {
        return false;
    }

    if (buffer->tail == buffer->head) {
        return false;
    }

    *value = buffer->data[buffer->tail];
    buffer->tail = (buffer->tail + 1u) % buffer->capacity;
    return true;
}

size_t CircularBufferCount(const circular_buffer_t *buffer)
{
    if (buffer == NULL || buffer->capacity < 2u) {
        return 0u;
    }

    if (buffer->head >= buffer->tail) {
        return buffer->head - buffer->tail;
    }
    return buffer->capacity - buffer->tail + buffer->head;
}

size_t CircularBufferUsableCapacity(const circular_buffer_t *buffer)
{
    if (buffer == NULL || buffer->capacity < 2u) {
        return 0u;
    }
    return buffer->capacity - 1u;
}
