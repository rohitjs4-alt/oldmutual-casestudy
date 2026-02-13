import { createTemplateAction } from '@backstage/plugin-scaffolder-node';
import fs from 'fs-extra';
import path from 'path';

/**
 * Custom Backstage action that creates a file in the temporary workspace
 * Action ID: my:custom:action
 */
export const createFileAction = () => {
  return createTemplateAction<{
    filename: string;
    content: string;
  }>({
    id: 'my:custom:action',
    description: 'Creates a new file in the temporary workspace',
    schema: {
      input: {
        type: 'object',
        required: ['filename', 'content'],
        properties: {
          filename: {
            title: 'File Name',
            description: 'Name of the file to create',
            type: 'string',
          },
          content: {
            title: 'File Content',
            description: 'Content to write to the file',
            type: 'string',
          },
        },
      },
    },
    async handler(ctx) {
      const { filename, content } = ctx.input;
      
      // Create file in the workspace directory
      const filePath = path.join(ctx.workspacePath, filename);
      
      ctx.logger.info(`Creating file: ${filePath}`);
      
      try {
        await fs.writeFile(filePath, content, 'utf-8');
        ctx.logger.info(`File created successfully: ${filename}`);
      } catch (error) {
        ctx.logger.error(`Failed to create file: ${error}`);
        throw error;
      }
    },
  });
};
