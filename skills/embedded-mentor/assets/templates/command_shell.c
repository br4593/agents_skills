#include <stddef.h>
#include <stdint.h>
#include <string.h>

typedef enum {
    CMD_OK = 0,
    CMD_ERR_UNKNOWN,
    CMD_ERR_BAD_ARGS,
    CMD_ERR_DENIED,
} cmd_status_t;

typedef cmd_status_t (*cmd_handler_t)(int argc, const char *const argv[]);

typedef struct {
    const char *name;
    const char *help;
    cmd_handler_t handler;
    uint32_t flags;
} command_t;

static cmd_status_t CmdVersion(int argc, const char *const argv[]);
static cmd_status_t CmdHelp(int argc, const char *const argv[]);

static const command_t kCommands[] = {
    {"version", "Print firmware and board version", CmdVersion, 0u},
    {"help", "List commands", CmdHelp, 0u},
};

cmd_status_t CommandDispatch(int argc, const char *const argv[])
{
    if (argc <= 0 || argv == NULL || argv[0] == NULL) {
        return CMD_ERR_BAD_ARGS;
    }

    for (size_t i = 0; i < sizeof(kCommands) / sizeof(kCommands[0]); ++i) {
        if (strcmp(argv[0], kCommands[i].name) == 0) {
            return kCommands[i].handler(argc, argv);
        }
    }

    return CMD_ERR_UNKNOWN;
}

static cmd_status_t CmdVersion(int argc, const char *const argv[])
{
    (void)argc;
    (void)argv;
    /* Print build, board revision, protocol version, and reset cause here. */
    return CMD_OK;
}

static cmd_status_t CmdHelp(int argc, const char *const argv[])
{
    (void)argc;
    (void)argv;
    /* Iterate kCommands and print name/help via the project's output API. */
    return CMD_OK;
}
